from odoo import models, fields, api, _
from odoo.exceptions import ValidationError
from datetime import date, timedelta


class BsiTimeoffAllocation(models.Model):
    _inherit = 'hr.leave.allocation'
    _description = 'Bulk Timeoff Allocation Wizard'

    # name = fields.Char(string="Reference", readonly=True)
    employee_ids = fields.Many2many('hr.employee', string="Employees", required=True)
    # holiday_status_id = fields.Many2one('hr.leave.type', string="Time Off Type", required=True)
    # allocation = fields.Float(string="Allocation per Month", default=1.5, required=True)

    # start_date = fields.Date(required=True)
    # end_date = fields.Date(required=True)

   