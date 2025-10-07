from odoo import http, fields
from odoo.http import request

class POSAppointmentController(http.Controller):

    @http.route('/pos/appointments', type='json', auth='user')
    def get_appointments(self, **kwargs):
        appointments = request.env['calendar.event'].sudo().search([
            ('is_salon_appointment', '=', True),
            ('start', '>=', fields.Datetime.now())
        ])
        return [{
            'id': appt.id,
            'name': appt.name,
            'start': appt.start,
            'stop': appt.stop,
            'partner_id': appt.partner_id.id if appt.partner_id else False,
            'pos_order_id': appt.pos_order_id.id if appt.pos_order_id else False,
            'notes': appt.description,
        } for appt in appointments]

    @http.route('/pos/book_appointment', type='json', auth='user')
    def book_appointment(self, **kwargs):
        vals = kwargs.copy()
        vals['is_salon_appointment'] = True
        appt = request.env['calendar.event'].sudo().create(vals)
        return {
            'id': appt.id,
            'name': appt.name,
        }
