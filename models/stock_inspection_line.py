from odoo import fields, models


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