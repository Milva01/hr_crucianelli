"""@file
Puesto con las personas que lo ocupan hoy, como principal o como secundario.
"""
from odoo import api, fields, models
from odoo.fields import Domain


class HrJob(models.Model):
    """Puesto que sabe quién lo ocupa."""

    _inherit = "hr.job"

    occupant_count = fields.Integer(
        string="Personas asignadas", compute="_compute_occupant_count", groups="hr.group_hr_user",
        help="Personas activas con este puesto como principal o como secundario vigente.",
    )

    def _occupants_domain(self):
        """@return Dominio de `hr.employee` activos con alguno de estos puestos, principal o secundario vigente."""
        today = fields.Date.context_today(self)
        assignments = self.env["hr.employee.job.assignment"].search([
            ("job_id", "in", self.ids), ("date_start", "<=", today),
            "|", ("date_end", "=", False), ("date_end", ">=", today),
        ])
        return Domain("job_id", "in", self.ids) | Domain("id", "in", assignments.employee_id.ids)

    @api.depends_context("uid", "allowed_company_ids")
    def _compute_occupant_count(self):
        """Cuenta una vez a quien tiene el puesto de las dos formas."""
        for job in self:
            job.occupant_count = self.env["hr.employee"].search_count(job._occupants_domain()) if job.ids else 0

    def action_open_occupants(self):
        """Abre las personas asignadas al puesto."""
        self.ensure_one()
        return {
            "type": "ir.actions.act_window",
            "name": f"Personas asignadas: {self.name}",
            "res_model": "hr.employee",
            "view_mode": "list,form",
            "domain": list(self._occupants_domain()),
            "context": {"create": False},
        }
