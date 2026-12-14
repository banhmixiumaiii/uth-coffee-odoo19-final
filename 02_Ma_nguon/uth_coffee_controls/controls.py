from odoo import api, models
from odoo.exceptions import AccessError, UserError
from odoo.addons.uth_coffee_checkout.checkout import inside, _TRUST, ERROR, manager


class SessionControl(models.Model):
    _inherit = "pos.session"

    def uth_authorize(self, operation, pin, payload):
        # Serialize simultaneous attempts. Repeatable-read conflicts retry with
        # a fresh snapshot, including any failed attempts committed meanwhile.
        self._check_open(operation)
        self.env.cr.execute("UPDATE uth_pin_policy SET write_date=NOW()")
        return super().uth_authorize(operation, pin, payload)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get("state", "opening_control") != "opening_control" or vals.get("cash_register_balance_end_real"):
                raise AccessError(ERROR)
        return super().create(vals_list)

    def write(self, vals):
        if not inside(self) and set(vals) & {"state", "cash_real_transaction", "stop_at", "move_id"}:
            raise AccessError(ERROR)
        return super().write(vals)


class OrderControl(models.Model):
    _inherit = "pos.order"

    def action_pos_order_paid(self):
        for order in self:
            if not inside(order):
                raise AccessError(ERROR)
            if order.amount_total >= 0:
                cash = sum(p.amount for p in order.payment_ids if p.payment_method_id.is_cash_count)
                if cash < 0:
                    raise UserError("Không trả tiền thừa vượt phần nhận bằng tiền mặt.")
        return super().action_pos_order_paid()

    def _generate_pos_order_invoice(self):
        # A paid order may be invoiced from the backend after the POS has closed.
        self.ensure_one()
        if self.state not in ("paid", "done") or not self.payment_ids:
            raise AccessError(ERROR)
        return super(OrderControl, self.with_context(_uth_scope=_TRUST))._generate_pos_order_invoice()

    def write(self, vals):
        locked = {"amount_paid", "amount_return", "amount_total", "lines", "session_id", "state", "user_id"}
        if not inside(self) and locked.intersection(vals) and any(o.state in ("paid","done","invoiced") for o in self):
            raise AccessError(ERROR)
        return super().write(vals)

    def unlink(self):
        if any(o.state in ("paid","done","invoiced") for o in self):
            raise AccessError(ERROR)
        return super().unlink()


class ConfigControl(models.Model):
    _inherit = "pos.config"

    def write(self, vals):
        if not self.env.su and not manager(self.env) and set(vals).intersection({
            "payment_method_ids", "cash_control", "module_pos_hr", "iface_cashdrawer",
            "iface_printbill", "company_id", "journal_id", "invoice_journal_id",
            "amount_authorized_diff", "set_maximum_difference", "self_ordering_mode",
        }):
            raise AccessError("Chỉ quản lý được sửa cấu hình quầy.")
        return super().write(vals)
