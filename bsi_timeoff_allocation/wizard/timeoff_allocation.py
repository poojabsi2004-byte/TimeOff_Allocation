from odoo import fields, models, api, _
from odoo.exceptions import ValidationError
from datetime import date, timedelta

class BSITimeoffAllocationWizard(models.TransientModel):
    _name = "bsi.timeoff.allocation.wizard"
    _description = "BSI Timeoff Allocation"
    
    name = fields.Char(string="Reference", readonly=True)
    employee_ids = fields.Many2many('hr.employee', string="Employees", required=True)
    holiday_status_id = fields.Many2one('hr.leave.type', string="Time Off Type", required=True)
    allocation = fields.Float(string="Allocation per Month", default=1.5, required=True)

    start_date = fields.Date(required=True)
    end_date = fields.Date(required=True)
    
    # @api.onchange('employee_ids', 'holiday_status_id')
    # def _onchange_name(self):
    #     if self.employee_ids and self.holiday_status_id:
    #         emp = self.employee_ids[0]
    #         today = fields.Date.today()

    #         month = today.strftime("%b").upper()
    #         year = today.strftime("%y")

    #         leave_short = self.holiday_status_id.name or ''
    #         self.name = f"{month}{year} - {leave_short} - {emp.name}"


    # def _get_month_range(self, start, end):
    #     """Yield month start dates between range"""
    #     current = start.replace(day=1)

    #     while current <= end:
    #         yield current
    #         if current.month == 12:
    #             current = current.replace(year=current.year + 1, month=1, day=1)
    #         else:
    #             current = current.replace(month=current.month + 1, day=1)

    # def action_create_allocation(self):

    #     if self.start_date > self.end_date:
    #         raise ValidationError("End date must be greater than start date.")

    #     Allocation = self.env['hr.leave.allocation'].sudo()

    #     for emp in self.employee_ids:

    #         for month_start in self._get_month_range(self.start_date, self.end_date):

    #             # Month end
    #             if month_start.month == 12:
    #                 month_end = month_start.replace(day=31)
    #             else:
    #                 next_month = month_start.replace(month=month_start.month + 1, day=1)
    #                 month_end = next_month - timedelta(days=1)

    #             if month_end > self.end_date:
    #                 month_end = self.end_date

    #             # Allocation name
    #             month = month_start.strftime("%b").upper()
    #             year = month_start.strftime("%y")

    #             alloc_name = f"{month}{year} - {self.holiday_status_id.name} - {emp.name}"

    #             alloc = Allocation.create({
    #                 'name': alloc_name,
    #                 'employee_ids': emp.id,
    #                 'holiday_status_id': self.holiday_status_id.id,
    #                 'number_of_days': self.allocation,
    #                 'allocation_type': 'regular',
    #                 'date_from': month_start,
    #                 'date_to': month_end,
    #                 'state': 'confirm',
    #             })

    #             # auto approve

    #     return {'type': 'ir.actions.act_window_close'}
    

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
        current = start.replace(day=1)

        while current <= end:
            yield current
            if current.month == 12:
                current = current.replace(year=current.year + 1, month=1, day=1)
            else:
                current = current.replace(month=current.month + 1, day=1)


    def action_create_allocation(self):

        if self.start_date > self.end_date:
            raise ValidationError("End date must be greater than start date.")

        Allocation = self.env['hr.leave.allocation'].sudo()

        for emp in self.employee_ids:

            for month_start in self._get_month_range(self.start_date, self.end_date):

                # month end
                if month_start.month == 12:
                    month_end = month_start.replace(day=31)
                else:
                    next_month = month_start.replace(month=month_start.month + 1, day=1)
                    month_end = next_month - timedelta(days=1)

                if month_end > self.end_date:
                    month_end = self.end_date

                # allocation name
                month = month_start.strftime("%b").upper()
                year = month_start.strftime("%y")
                alloc_name = f"{month}{year} - {self.holiday_status_id.name} - {emp.name}"

                alloc = Allocation.create({
                    'name': alloc_name,
                    'employee_ids': [(6, 0, [emp.id])],   # M2M FIX
                    'holiday_status_id': self.holiday_status_id.id,
                    'number_of_days': self.allocation,
                    'allocation_type': 'regular',
                    'date_from': month_start,
                    'date_to': month_end,
                    'state': 'confirm',
                })


        return {'type': 'ir.actions.act_window_close'}