"""My tasks on the phone: what to do for which customer by when, a timer that logs the time spent, done in one tap.

The timer is `mobile.timesheet.timer` (one per user); stopping it writes an ordinary timesheet line on the task, with the
user's rights, so the web's timesheets, the project's hours and the invoicing of time follow as usual.
"""
from odoo import _, api, fields, models
from odoo.exceptions import UserError

START, STOP, DONE = 'timer_start', 'timer_stop', 'task_done'
CLOSED = ('1_done', '1_canceled')
MIN_MINUTES = 1


class MobileTaskService(models.AbstractModel):
    _name = 'mobile.task.service'
    _inherit = 'mobile.record.service'
    _description = 'Mobile Task Service'

    _mobile_model = 'project.task'
    _mobile_feature = 'tasks'
    _mobile_create_capability = None
    _mobile_scope_capabilities = {'mine': 'view'}
    # Missing ones (other Odoo versions) are skipped.
    _mobile_core_field_names = [
        'project_id', 'partner_id', 'date_deadline', 'stage_id', 'allocated_hours', 'effective_hours', 'state',
        'description',
    ]
    _mobile_list_field_names = [
        'name', 'project_id', 'partner_id', 'date_deadline', 'stage_id', 'priority', 'state',
    ]

    @api.model
    def _mobile_domain(self, scope, params):
        if scope == 'mine':
            return [('user_ids', 'in', self.env.uid), ('state', 'not in', CLOSED)]
        return super()._mobile_domain(scope, params)

    @api.model
    def _mobile_search_domain(self, query):
        return ['|', '|', ('name', 'ilike', query), ('project_id', 'ilike', query), ('partner_id', 'ilike', query)]

    @api.model
    def _mobile_order(self, scope):
        return 'date_deadline asc, priority desc, id desc'

    # ------------------------------------------------------------------
    # Timer
    # ------------------------------------------------------------------

    @api.model
    def _timer(self):
        return self.env['mobile.timesheet.timer'].search([('user_id', '=', self.env.uid)], limit=1)

    @api.model
    def _can_log(self):
        return self.env.user.has_group('hr_timesheet.group_hr_timesheet_user')

    @api.model
    def _serialize(self, record, extra=None):
        values = super()._serialize(record, extra)
        timer = self._timer()
        # When the timer of the user runs on this task: the time it started (UTC), for the counter on the card.
        values['timer_start'] = fields.Datetime.to_string(timer.start) if timer and timer.task_id == record else False
        return values

    @api.model
    def _mobile_spec(self, record=None, values=None):
        spec = super()._mobile_spec(record, values)
        # Hours read as 02:30, as on the web (the task form's widget), not 2.5.
        for name in ('allocated_hours', 'effective_hours', 'planned_hours', 'remaining_hours'):
            if name in spec['fields']:
                spec['fields'][name]['widget'] = 'float_time'
        if record:
            timer = self._timer()
            spec['timer_start'] = fields.Datetime.to_string(timer.start) if timer and timer.task_id == record else False
        return spec

    @api.model
    def _button(self, name, label, style):
        return {'key': f'mobile:{name}', 'type': 'mobile', 'name': name, 'label': label, 'style': style, 'confirm': False}

    @api.model
    def _mobile_buttons(self, record, buttons):
        """Start / stop the timer and "Done" in place of the form's buttons (made for a desk)."""
        if record.state in CLOSED:
            return []
        result = []
        if self._can_log() and record.project_id:
            timer = self._timer()
            running = timer and timer.task_id == record
            result.append(self._button(STOP, _('Stop and log the time'), 'primary') if running
                          else self._button(START, _('Start the timer'), 'primary'))
        result.append(self._button(DONE, _('Done'), 'secondary'))
        return result

    @api.model
    def _mobile_run_button(self, record, name):
        if name == START:
            return self._start(record)
        if name == STOP:
            return self._stop(record)
        if name == DONE:
            if self._timer().task_id == record:
                self._stop(record)
            record.write({'state': '1_done'})
            return True
        return super()._mobile_run_button(record, name)

    @api.model
    def _start(self, task):
        """Start on `task`; a timer running on another task is stopped first (its time logged): one job at a time."""
        timer = self._timer()
        if timer and timer.task_id == task:
            return True
        if timer:
            self._stop(timer.task_id)
        self.env['mobile.timesheet.timer'].create({'task_id': task.id})
        return True

    @api.model
    def _stop(self, task):
        """Stop the timer of `task` and log the time spent as a timesheet line (one minute at least)."""
        timer = self._timer()
        if not timer or timer.task_id != task:
            raise UserError(_('No timer runs on this task.'))
        minutes = max(MIN_MINUTES, round((fields.Datetime.now() - timer.start).total_seconds() / 60))
        timer.unlink()
        self.env['account.analytic.line'].create({
            'task_id': task.id,
            'project_id': task.project_id.id,
            'name': task.name,
            'unit_amount': minutes / 60,
            'date': fields.Date.context_today(self),
        })
        return {'type': 'ir.actions.client', 'tag': 'display_notification', 'params': {
            'type': 'success', 'message': _('%(minutes)s minutes logged on %(task)s', minutes=minutes, task=task.name)}}
