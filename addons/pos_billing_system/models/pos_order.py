from odoo import api, fields, models


class PosOrder(models.Model):
    _inherit = 'pos.order'

    billing_reference = fields.Char(
        string='Billing Reference',
        copy=False,
        default=lambda self: self.env['ir.sequence'].next_by_code('pos.billing.reference') or 'New',
    )
    billing_due_date = fields.Date(string='Billing Due Date')
    payment_status = fields.Selection(
        [
            ('paid', 'Paid'),
            ('partial', 'Partially Paid'),
            ('unpaid', 'Unpaid'),
        ],
        string='Payment Status',
        compute='_compute_payment_status',
        store=True,
    )
    amount_due = fields.Monetary(
        string='Amount Due',
        compute='_compute_amount_due',
        currency_field='currency_id',
        store=True,
    )

    @api.depends('account_move.payment_state')
    def _compute_payment_status(self):
        for order in self:
            payment_state = order.account_move.payment_state if order.account_move else False
            if payment_state in ('paid', 'in_payment', 'reversed'):
                order.payment_status = 'paid'
            elif payment_state in ('partial',):
                order.payment_status = 'partial'
            else:
                order.payment_status = 'unpaid'

    @api.depends('amount_total', 'account_move.amount_residual')
    def _compute_amount_due(self):
        for order in self:
            if order.account_move:
                order.amount_due = max(order.account_move.amount_residual, 0.0)
            else:
                order.amount_due = order.amount_total
