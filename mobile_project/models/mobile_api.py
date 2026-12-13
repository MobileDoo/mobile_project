from odoo import _, api, models


class MobileApi(models.AbstractModel):
    _inherit = 'mobile.api'

    @api.model
    def _mobile_features(self):
        return super()._mobile_features() + ['tasks']

    @api.model
    def _mobile_record_services(self):
        return dict(super()._mobile_record_services(), tasks='mobile.task.service')

    @api.model
    def _mobile_access(self):
        access = super()._mobile_access()
        user = self.env.user
        if user.has_group('project.group_project_user') and self.env['project.task'].check_access_rights('read', raise_exception=False):
            # `log`: the time spent can be recorded (timesheets); without it, the timer is not offered.
            access['tasks'] = {'view': True, 'log': user.has_group('hr_timesheet.group_hr_timesheet_user')}
        return access

    @api.model
    def _mobile_home_tiles(self):
        return super()._mobile_home_tiles() + [
            {'key': 'tasks', 'label': _('My tasks'), 'feature': 'tasks', 'capability': 'view', 'sequence': 31},
        ]

    @api.model
    def _mobile_home_tabs(self):
        return super()._mobile_home_tabs() + [
            {'key': 'tasks', 'label': _('Tasks'), 'feature': 'tasks', 'capability': 'view', 'sequence': 26},
        ]
