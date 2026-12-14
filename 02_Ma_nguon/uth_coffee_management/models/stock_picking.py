from odoo import api, models, fields


RECIPE_CODES = frozenset({
    "UTH-KIT-CF001", "UTH-KIT-CF002", "UTH-KIT-CF003", "UTH-KIT-CF004",
    "UTH-KIT-TT001", "UTH-KIT-TT002", "UTH-KIT-TS001", "UTH-KIT-TS002",
})


class StockMove(models.Model):
    _inherit = "stock.move"

    uth_recipe_product_id = fields.Many2one(
        "product.product", string="UTH Recipe Drink", index=True, copy=False,
    )

    def _prepare_phantom_move_values(self, bom_line, product_qty, quantity_done):
        values = super()._prepare_phantom_move_values(bom_line, product_qty, quantity_done)
        if self.picking_id.pos_session_id and bom_line.bom_id.code in RECIPE_CODES:
            values["uth_recipe_product_id"] = self.product_id.id
        return values


class StockPicking(models.Model):
    _inherit = "stock.picking"

    @api.model
    def _uth_recipe_returns(self, lines):
        """Identify recipe refunds from historical moves or the current kit."""
        returns = {}
        for line in lines.filtered(lambda line: line.qty < 0):
            product = line.product_id
            original = line.refunded_orderline_id.order_id
            moves = original.picking_ids.move_ids.filtered(
                lambda move: move.state == "done" and move.uth_recipe_product_id == product
            )
            if moves:
                returns[line.id] = moves
                continue
            bom = self.env["mrp.bom"].sudo()._bom_find(
                product, company_id=line.company_id.id, bom_type="phantom",
            )[product]
            if bom.code in RECIPE_CODES:
                returns[line.id] = moves
        return returns

    @api.model
    def _create_picking_from_pos_order_lines(self, location_dest_id, lines, picking_type, partner=False):
        # Older sales and unlinked negative lines have no component issue to reverse.
        without_issue = [line_id for line_id, moves in self._uth_recipe_returns(lines).items() if not moves]
        return super()._create_picking_from_pos_order_lines(
            location_dest_id, lines - lines.browse(without_issue), picking_type, partner,
        )

    def _create_move_from_pos_order_lines(self, lines):
        self.ensure_one()
        returns = self._uth_recipe_returns(lines)
        regular_lines = lines - lines.browse(list(returns))
        if regular_lines:
            super()._create_move_from_pos_order_lines(regular_lines)

        quantities = {}
        for line in lines.browse(list(returns)):
            original_lines = line.refunded_orderline_id.order_id.lines.filtered(
                lambda original: original.product_id == line.product_id and original.qty > 0
            )
            sold_qty = sum(original_lines.mapped("qty"))
            for move in returns[line.id]:
                quantities[move] = quantities.get(move, 0) + move.quantity * abs(line.qty) / sold_qty

        values = []
        for move, qty in quantities.items():
            returned = move.returned_move_ids.filtered(lambda returned: returned.state != "cancel")
            remaining = move.quantity - sum(
                other.product_uom._compute_quantity(other.product_uom_qty, move.product_uom, round=False)
                for other in returned
            )
            qty = move.product_uom.round(min(qty, remaining))
            if qty <= 0:
                continue
            values.append({
                "picking_id": self.id,
                "picking_type_id": self.picking_type_id.id,
                "company_id": self.company_id.id,
                "product_id": move.product_id.id,
                "product_uom": move.product_uom.id,
                "product_uom_qty": qty,
                "location_id": move.location_dest_id.id,
                "location_dest_id": move.location_id.id,
                "origin_returned_move_id": move.id,
                "bom_line_id": move.bom_line_id.id,
            })
        if values:
            moves = self.env["stock.move"].create(values)._action_confirm()
            moves._add_mls_related_to_order(lines, are_qties_done=True)
            moves.picked = True
