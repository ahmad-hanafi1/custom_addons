from odoo import api, fields, models, _

class POSAppointment(models.Model):
    _inherit = "calendar.event"

    is_salon_appointment = fields.Boolean(
        string="Salon Appointment", default=False,
        help="Flag this event as a salon appointment booked from POS."
    )
    pos_order_id = fields.Many2one(
        'pos.order', string='POS Order',
        help="Link to POS Order if appointment is made during a sale.",
    )
