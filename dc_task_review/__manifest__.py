# -*- coding: utf-8 -*-
{
    "name": "Dynamo Cis | Project Tasks Review",
    "summary": "Add review process to project tasks with scoring, notes, and reviewer tracking.",
    "version": "16.0.0.1.0",
    "description": """
This module adds a comprehensive review process to Odoo Project Tasks. It allows users to:
- Create reviews for project tasks, including review date, reviewer, notes, and a score from 1 to 5.
- View and manage all task reviews from a dedicated menu under Project > Task Reviews.
- See a smart button on each task form showing the number of reviews for that task.
- Enhance project quality and accountability by tracking feedback and performance on tasks.

Key Features:
- Linked to standard project.task
- Reviewer selection from users
- Rich text notes
- Score selection (1-5)
- Modern, animated, and colorful review form (with custom styles)
""",
    "category": "Project",
    "author": "Eman Taha <emeytahaz@gmail.com> For Dynamo Cis",
    "depends": ["project"],
    "data": [
        "security/ir.model.access.csv",
        "data/review_sequence_date.xml",
        "views/project_task_review_views.xml",
        "views/project_task_views.xml",
    ],
    "assets": {
        "web.assets_backend": [
            "dc_task_review/static/src/css/review_form.css",
        ],
    },
    "auto_install": False,
    "installable": True,
    "application": True,
}
