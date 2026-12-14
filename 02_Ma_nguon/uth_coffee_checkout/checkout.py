import hashlib
import json
import math
import re
import secrets
from datetime import timedelta

from passlib.hash import pbkdf2_sha512
from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError

# Only internal ORM calls can carry this identity, never JSON input.
_TRUST = object()
ERROR = "Cần xác thực tại quầy cho đúng giao dịch."


def inside(records):
    return records.env.context.get('_uth_scope') is _TRUST


def manager(env):
    return env.user.has_group('point_of_sale.group_pos_manager')


def pos_user(env):
    if not env.user.has_group('point_of_sale.group_pos_user'):
        raise AccessError("Không có quyền POS.")


def digest(value):
    return hashlib.sha256(value.encode()).hexdigest()


class PinPolicy(models.Model):
    _name = 'uth.pin.policy'
    _description = 'Chính sách PIN UTH'
    verifier = fields.Char(copy=False)
    revision = fields.Integer(default=0)

    @api.model
    def _locked(self):
        self.env.cr.execute("SELECT id FROM uth_pin_policy ORDER BY id LIMIT 1 FOR UPDATE")
        row = self.env.cr.fetchone()
        if not row:
            raise UserError("Quản trị viên chưa thiết lập PIN.")
        policy = self.sudo().browse(row[0])
        policy.invalidate_recordset()
        return policy

    @api.model
    def change_shop_pin(self, value):
        if not self.env.user.has_group('base.group_system'):
            raise AccessError("Chỉ chủ quán được thiết lập PIN.")
        if not isinstance(value, str) or not re.fullmatch('[0-9]{6,10}', value) or len(set(value)) < 3:
            raise UserError("Dùng 6–10 chữ số với ít nhất 3 chữ số khác nhau.")
        policy = self._locked()
        policy.write({'verifier': pbkdf2_sha512.using(rounds=200000).hash(value),
                      'revision': policy.revision + 1})
        self.env['uth.pin.event']._record('change', 'done')
        return True


class PinEvent(models.Model):
    _name = 'uth.pin.event'
    _description = 'Lịch sử xác thực UTH'
    _order = 'id desc'

    actor_id = fields.Many2one('res.users', required=True)
    session_id = fields.Many2one('pos.session')
    operation = fields.Char(required=True)
    result = fields.Char(required=True)
    fingerprint = fields.Char()
    ticket = fields.Char(index=True, copy=False, groups='base.group_system')
    revision = fields.Integer()

    @api.model
    def _record(self, operation, result, **vals):
        return self.sudo().create(dict(vals, actor_id=self.env.uid, operation=operation, result=result))


class Session(models.Model):
    _inherit = 'pos.session'

    def _set_opening_control_data(self, cashbox_value, notes):
        if self.state != 'opening_control':
            raise AccessError(ERROR)
        return super(Session, self.with_context(_uth_scope=_TRUST))._set_opening_control_data(cashbox_value, notes)

    def _check_open(self, operation):
        self.ensure_one()
        pos_user(self.env)
        self.check_access('write')
        if self.company_id != self.env.company or self.state != 'opened':
            raise UserError("Phiên không mở hoặc sai công ty.")
        if operation in ('refund', 'in', 'out') and not manager(self.env):
            raise AccessError("Nghiệp vụ này dành cho quản lý.")

    def uth_authorize(self, operation, pin, payload):
        if operation not in ('sale', 'refund', 'drawer', 'in', 'out', 'close'):
            raise UserError(ERROR)
        self._check_open(operation)
        policy = self.env['uth.pin.policy']._locked()
        events = self.env['uth.pin.event']
        vals = {'session_id': self.id, 'revision': policy.revision}
        recent = events.sudo().search_count([
            ('actor_id', '=', self.env.uid), ('result', '=', 'failed'),
            ('create_date', '>=', fields.Datetime.now() - timedelta(minutes=10))])
        if recent >= 5:
            events._record(operation, 'locked', **vals)
            return {'error': 'Đã đạt giới hạn 5 lần sai. Vui lòng thử lại sau 10 phút.'}
        if not (policy.verifier and isinstance(pin, str) and len(pin) <= 10
                and pbkdf2_sha512.verify(pin, policy.verifier)):
            events._record(operation, 'failed', **vals)
            return {'error': 'PIN không đúng. Chưa ghi giao dịch.'}
        ticket = secrets.token_urlsafe(32)
        events._record(operation, 'approved', ticket=digest(ticket),
                       fingerprint=self._fingerprint(payload), **vals)
        return {'ticket': ticket}

    def _fingerprint(self, payload):
        return digest(json.dumps(payload, sort_keys=True, allow_nan=False, separators=(',', ':')))

    def _consume(self, operation, payload, ticket):
        self._check_open(operation)
        policy = self.env['uth.pin.policy']._locked()
        if not ticket or not isinstance(ticket, str):
            raise AccessError(ERROR)
        event = self.env['uth.pin.event'].sudo().search([
            ('actor_id', '=', self.env.uid), ('session_id', '=', self.id),
            ('ticket', '=', digest(ticket)), ('operation', '=', operation),
            ('result', '=', 'approved'), ('revision', '=', policy.revision),
            ('fingerprint', '=', self._fingerprint(payload)),
            ('create_date', '>=', fields.Datetime.now() - timedelta(seconds=90))], limit=1)
        if not event:
            raise AccessError(ERROR)
        # Concurrent replays conflict on this row, and are retried against the new state.
        event.write({'ticket': False, 'result': 'done'})

    def uth_drawer(self, ticket):
        self._consume('drawer', [], ticket)
        return True

    def try_cash_in_out(self, _type, amount, reason, partner_id, extras):
        if _type not in ('in', 'out') or not math.isfinite(amount) or amount <= 0 or not reason.strip():
            raise UserError("Kiểm tra lại số tiền và lý do.")
        self._consume(_type, [str(round(amount)), reason], extras.get('uth_ticket'))
        return super(Session, self.with_context(_uth_scope=_TRUST)).try_cash_in_out(
            _type, amount, reason, self.env.user.partner_id.id,
            {k: extras[k] for k in ('formattedAmount', 'translatedType')})

    def delete_cash_in_out(self, absl_id, partner_id):
        raise AccessError("Vui lòng thực hiện bút toán điều chỉnh có xác thực.")

    def uth_close(self, counted, notes, pairs, ticket):
        if not math.isfinite(counted) or counted < 0 or any(not math.isfinite(v) for _, v in pairs):
            raise UserError("Số tiền không hợp lệ.")
        self._consume('close', [str(round(counted)), pairs], ticket)
        self.env.cr.execute("SELECT id FROM pos_session WHERE id=%s FOR UPDATE", [self.id])
        session = self.with_context(_uth_scope=_TRUST)
        if not manager(self.env) and (not self.currency_id.is_zero(counted - self.cash_register_balance_end)
                                      or any(not self.currency_id.is_zero(v) for _, v in pairs)):
            raise AccessError("Chỉ quản lý được xử lý chênh lệch.")
        result = session.post_closing_cash_details(counted)
        if not result.get('successful'):
            raise UserError(result.get('message') or ERROR)
        session.update_closing_control_state_session(notes)
        result = session.close_session_from_ui(pairs)
        if not result.get('successful'):
            raise UserError(result.get('message') or ERROR)
        return result

    def write(self, vals):
        if not inside(self) and (vals.get('state') in ('closing_control', 'closed')
                or 'cash_register_balance_end_real' in vals
                or ('cash_register_balance_start' in vals and any(s.state != 'opening_control' for s in self))):
            raise AccessError(ERROR)
        return super().write(vals)

    def action_pos_session_closing_control(self, *args, **kwargs):
        if not inside(self):
            raise AccessError(ERROR)
        return super().action_pos_session_closing_control(*args, **kwargs)

    def action_pos_session_close(self, *args, **kwargs):
        if not inside(self):
            raise AccessError(ERROR)
        return super().action_pos_session_close(*args, **kwargs)


class Order(models.Model):
    _inherit = 'pos.order'

    @api.model
    def _process_order(self, order, existing_order):
        if order.get('state') == 'draft':
            # Keep unconfirmed payment input local to the checkout screen.
            order.pop('payment_ids', None)
            order['amount_paid'] = order['amount_return'] = 0
            return super()._process_order(order, existing_order)
        if order.get('state') != 'paid':
            raise UserError(ERROR)
        pos_user(self.env)
        session = self.env['pos.session'].browse(order['session_id'])
        session._check_open('sale')
        if existing_order and existing_order.session_id != session:
            raise UserError(ERROR)
        for field in ('payment_ids', 'lines'):
            ids = set(existing_order[field].ids if existing_order else [])
            for cmd in order.get(field, []):
                if cmd[0] not in (0, 1, 2, 3, 4) or (cmd[0] and cmd[1] not in ids):
                    raise UserError(ERROR)
                if len(cmd) > 2 and isinstance(cmd[2], dict) and 'pos_order_id' in cmd[2]:
                    if cmd[2]['pos_order_id'] not in (False, existing_order.id if existing_order else False):
                        raise UserError(ERROR)
        scoped = self.with_context(_uth_scope=_TRUST)
        order['user_id'] = self.env.uid
        return super(Order, scoped)._process_order(order, existing_order.with_env(scoped.env) if existing_order else False)

    def action_pos_order_paid(self):
        self.ensure_one()
        if not inside(self):
            raise AccessError(ERROR)
        lines = self.payment_ids
        if not lines or lines.payment_method_id - self.session_id.payment_method_ids:
            raise UserError("Phương thức thanh toán không hợp lệ.")
        refund = self.amount_total < 0 or any(l.qty < 0 or l.refunded_orderline_id for l in self.lines)
        cash = any(l.payment_method_id.is_cash_count and l.amount for l in lines)
        if any(l.amount < 0 and not l.is_change for l in lines):
            refund = True
        if any(l.is_change and (l.amount > 0 or not l.payment_method_id.is_cash_count) for l in lines):
            raise UserError(ERROR)
        if cash or refund:
            values = sorted([[l.payment_method_id.id, round(l.amount)] for l in lines if not l.is_change and l.amount])
            self.session_id._consume('refund' if refund else 'sale',
                [self.uuid, round(self.amount_total), values], self.env.context.get('uth_ticket'))
        return super().action_pos_order_paid()

    @api.model_create_multi
    def create(self, vals_list):
        if not inside(self) and any(v.get('state', 'draft') not in ('draft', 'cancel')
                                    or v.get('payment_ids') for v in vals_list):
            raise AccessError(ERROR)
        return super().create(vals_list)

    def write(self, vals):
        if not inside(self) and (vals.get('state') in ('paid', 'done', 'invoiced')
                or vals.get('payment_ids') or (vals.get('amount_paid') and any(o.state == 'draft' for o in self))):
            raise AccessError(ERROR)
        return super().write(vals)

    def refund(self):
        if not manager(self.env):
            raise AccessError("Chỉ quản lý được hoàn tiền.")
        raise UserError("Hãy hoàn tiền tại quầy POS để xác nhận bằng PIN.")


class Payment(models.Model):
    _inherit = 'pos.payment'

    @api.model_create_multi
    def create(self, vals_list):
        if not inside(self):
            raise AccessError(ERROR)
        return super().create(vals_list)

    def write(self, vals):
        if not inside(self) and set(vals) & {'amount','payment_method_id','pos_order_id','is_change'}:
            raise AccessError(ERROR)
        return super().write(vals)

    def unlink(self):
        if self and not inside(self):
            raise AccessError(ERROR)
        return super().unlink()


class Statement(models.Model):
    _inherit = 'account.bank.statement.line'

    @api.model_create_multi
    def create(self, vals_list):
        if not inside(self) and any(v.get('pos_session_id') for v in vals_list):
            raise AccessError(ERROR)
        return super().create(vals_list)

    def write(self, vals):
        if not inside(self) and (vals.get('pos_session_id') or
                (set(vals) & {'amount', 'pos_session_id'} and self.filtered('pos_session_id'))):
            raise AccessError(ERROR)
        return super().write(vals)

    def unlink(self):
        if not inside(self) and self.filtered('pos_session_id'):
            raise AccessError(ERROR)
        return super().unlink()
