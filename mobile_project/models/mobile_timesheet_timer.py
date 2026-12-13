"""The running timer of a user on a task (Odoo Community has no timer: Enterprise's `timer` module does it).

One at a time per user, kept on the server: the phone may be switched off, the time still runs. Stopping it writes a
timesheet line of the time spent, as if it had been typed in.
"""
from odoo import fields, models


class MobileTimesheetTimer(models.Model):
    _name = 'mobile.timesheet.timer'
    _description = 'Mobile Timesheet Timer'
    _log_access = False

    user_id = fields.Many2one('res.users', required=True, default=lambda self: self.env.user, ondelete='cascade', index=True)
    task_id = fields.Many2one('project.task', required=True, ondelete='cascade')
    start = fields.Datetime(required=True, default=fields.Datetime.now)

    _sql_constraints = [('one_per_user', 'unique(user_id)', 'A user runs one timer at a time.')]
