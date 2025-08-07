# -*- coding: utf-8 -*-

from odoo import fields, models, api, _


class ProjectTaskReview(models.Model):
    _name = "project.task.review"
    _description = "Project tasks Reviews"

    name = fields.Char(
        string="Name",
        help="Review name it takes sequence by default, no need to add value here",
        readonly=True,
        copy=False,
    )

    review_date = fields.Date(
        string="Review Date",
        default=fields.Date.today(),
        help="Review Date, by default it is current date but can be changed",
    )

    reviewer_id = fields.Many2one(
        comodel_name="res.users",
        string="Reviewer",
        default=lambda self: self.env.uid,
    )

    notes = fields.Html(
        string="Notes",
        help="Add Review Notes",
    )

    score = fields.Selection(
        selection=[
            ("0", "0"),
            ("1", "1"),
            ("2", "2"),
            ("3", "3"),
            ("4", "4"),
            ("5", "5"),
        ],
        default="1",
        string="Score",
        required=True,
    )

    task_id = fields.Many2one(
        comodel_name="project.task",
        string="Task",
        required=True,
        help="Link the review to a specific task",
    )

    @api.model
    def create(self, vals):
        if not vals.get('name'):
            vals['name'] = self.env['ir.sequence'].next_by_code('project.task.review.seq') or _('New')
        return super().create(vals)

