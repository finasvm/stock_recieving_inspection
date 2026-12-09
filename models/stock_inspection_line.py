from odoo import fields, models,api
from odoo.exceptions import ValidationError


class StockInspectionLine(models.Model):
    _name = 'stock.inspection.line'
    _description = 'Stock Inspection Line'

    inspection_id = fields.Many2one(
        'stock.inspection',
        string='Inspection',
        required=True,
        ondelete='cascade'
    )

    product_id = fields.Many2one(
        'product.product',
        string='Product',
        required=True
    )

    received_qty = fields.Float(
        string='Received Quantity'
    )

    accepted_qty = fields.Float(
        string='Accepted Quantity'
    )

    damaged_qty = fields.Float(
        string='Damaged Quantity'
    )

    remarks = fields.Char(
        string='Remarks'
    )
    pending_qty = fields.Float(
        string='Pending Quantity',
        compute='_compute_pending_qty',
        store=True
    )

    @api.depends('received_qty', 'accepted_qty', 'damaged_qty')
    def _compute_pending_qty(self):
        for line in self:
            line.pending_qty = (
                    line.received_qty
                    - line.accepted_qty
                    - line.damaged_qty
            )

    @api.constrains('received_qty', 'accepted_qty', 'damaged_qty')
    def _check_inspection_quantities(self):
        for line in self:
            if line.received_qty < 0:
                raise ValidationError(
                    "Received quantity cannot be negative."
                )

            if line.accepted_qty < 0 or line.damaged_qty < 0:
                raise ValidationError(
                    "Accepted and damaged quantities cannot be negative."
                )

            if line.accepted_qty + line.damaged_qty > line.received_qty:
                raise ValidationError(
                    "Accepted and damaged quantities cannot exceed received quantity."
                )