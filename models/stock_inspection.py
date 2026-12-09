from odoo import fields, models,api
from odoo.exceptions import UserError


class StockInspection(models.Model):
    _name = 'stock.inspection'
    _description = 'stock inspection'
    _order = 'name'

    name=fields.Char(string='Name')
    picking_id=fields.Many2one('stock.picking')
    inspection_date=fields.Datetime(string='Inspection Date')
    inspector_ids=fields.Many2many('hr.employee')
    state = fields.Selection(
        selection=[
            ('draft', 'Draft'),
            ('in_progress', 'In Progress'),
            ('approved', 'Approved'),
            ('rejected', 'Rejected'),
        ],
        string='Status',
        default='draft',
        required=True,
        tracking=True,
    )
    notes=fields.Text(string='Notes')
    line_ids = fields.One2many(
        'stock.inspection.line',
        'inspection_id',
        string='Inspection Lines'
    )

    @api.onchange('picking_id')
    def _onchange_picking_id(self):
        for inspection in self:
            inspection.line_ids = [(5, 0, 0)]

            if inspection.picking_id:
                lines = []

                for move in inspection.picking_id.move_ids:
                    if move.state != 'cancel' and move.product_id:
                        lines.append((0, 0, {
                            'product_id': move.product_id.id,
                            'received_qty': move.product_uom_qty,
                        }))

                inspection.line_ids = lines

    def action_start_inspection(self):
        for inspection in self:
            if not inspection.line_ids:
                raise UserError(
                    "Please add inspection lines before starting."
                )

            inspection.state = 'in_progress'

    def action_approve(self):
        for inspection in self:
            if not inspection.line_ids:
                raise UserError(
                    "You cannot approve an inspection without inspection lines."
                )

            for line in inspection.line_ids:
                if line.pending_qty > 0:
                    raise UserError(
                        "Please complete all product inspections "
                        "before approving."
                    )

            inspection.state = 'approved'

    def action_reject(self):
        for inspection in self:
            inspection.state = 'rejected'
