# -*- coding: utf-8 -*-
from odoo import fields, models, api, _
from odoo.exceptions import ValidationError
from datetime import date, timedelta

class BSITimeoffAllocationWizard(models.TransientModel):
    _name = "bsi.timeoff.allocation.wizard"
    _description = "BSI Timeoff Allocation"
    
    name = fields.Char(string="Reference", readonly=True)
    employee_ids = fields.Many2many('hr.employee', string="Employees", required=True)
    holiday_status_id = fields.Many2one('hr.leave.type', string="Time Off Type", required=True)
    number_of_days_display = fields.Float(string="Allocation", required=True)
    start_date = fields.Date(required=True)
    end_date = fields.Date(required=True)

    @api.onchange('employee_ids', 'holiday_status_id')
    def _onchange_name(self):
        if self.employee_ids and self.holiday_status_id:
            emp = self.employee_ids[0]
            today = fields.Date.today()
            month = today.strftime("%b").upper()
            year = today.strftime("%y")
            leave_short = self.holiday_status_id.name or ''
            self.name = f"{month}{year} - {leave_short} - {emp.name}"

    def _get_month_range(self, start, end):
        months = []
        total_months = (end.year - start.year) * 12 + (end.month - start.month)
        current = start.replace(day=1)
        for i in range(total_months + 1):
            months.append(current)
            if current.month == 12:
                current = current.replace(year=current.year + 1, month=1, day=1)
            else:
                current = current.replace(month=current.month + 1, day=1)
        return months

    def action_create_allocation(self):
        if self.start_date > self.end_date:
            raise ValidationError("End date must be greater than start date.")
        
        Allocation = self.env['hr.leave.allocation'].sudo()
        for emp in self.employee_ids:
            for month_start in self._get_month_range(self.start_date, self.end_date):
                month = month_start.strftime("%b").upper()
                year = month_start.strftime("%y")
                alloc_name = f"{month}{year} - {self.holiday_status_id.name} - {emp.name}"
                print("--- - \n\n self.allocation", self.number_of_days_display)
                Allocation.create({
                    'name': alloc_name,
                    'employee_id': emp.id,
                    'holiday_status_id': self.holiday_status_id.id,
                    'number_of_days': self.number_of_days_display,
                    'allocation_type': 'regular',
                    'date_from': month_start,
                    'date_to': self.end_date,
                    'state': 'confirm',
                })
        return {'type': 'ir.actions.act_window_close'}
