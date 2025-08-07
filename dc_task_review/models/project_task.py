# -*- coding: utf-8 -*-

from odoo import _, api, fields, models

class ProjectTask(models.Model):
    _inherit = "project.task"

    review_ids = fields.One2many(
        comodel_name="project.task.review",
        inverse_name="task_id",
        string="Task Reviews",
    )

    review_count = fields.Integer(
        string="Review Count",
        compute="_compute_review_count",
    )

    @api.depends("review_ids")
    def _compute_review_count(self):
        for task in self:
            task.review_count = len(task.review_ids)

    def action_view_task_reviews(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': _('Task Reviews'),
            'res_model': 'project.task.review',
            'view_mode': 'tree,form',
            'domain': [('task_id', '=', self.id)],
            'context': {'default_task_id': self.id},
        }