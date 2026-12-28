"""@file
Tests de «Registrar baja» desde la fila de Empleados y de las personas asignadas a un puesto.
"""
from datetime import timedelta

from lxml import etree

from odoo import fields
from odoo.exceptions import UserError
from odoo.tests import Form, TransactionCase, new_test_user, tagged


@tagged("post_install", "-at_install")
class TestBajaYPuesto(TransactionCase):
    """Con el rol Oficial de Empleados, que es el que usa RR. HH."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.today = fields.Date.context_today(cls.env.user)
        cls.rrhh = new_test_user(cls.env, login="rrhh_baja_puesto", groups="hr.group_hr_user")
        cls.puesto = cls.env["hr.job"].create({"name": "Soldador de prueba"})
        cls.otro = cls.env["hr.job"].create({"name": "Pañolero de prueba"})
        cls.sector = cls.env["hr.department"].create({"name": "Sector de prueba"})
        Employee = cls.env["hr.employee"]
        cls.principal = Employee.create({"name": "Principal", "job_id": cls.puesto.id})
        cls.secundario = Employee.create({"name": "Secundario", "job_id": cls.otro.id})
        cls.vencido = Employee.create({"name": "Vencido", "job_id": cls.otro.id})
        cls.archivado = Employee.create({"name": "Archivado", "job_id": cls.puesto.id})
        cls.archivado.action_archive()
        cls._asignar(cls.secundario, -10, None)
        cls._asignar(cls.principal, -10, None)
        cls._asignar(cls.vencido, -10, -1)

    @classmethod
    def _asignar(cls, employee, desde, hasta):
        cls.env["hr.employee.job.assignment"].create({
            "employee_id": employee.id, "job_id": cls.puesto.id, "department_id": cls.sector.id,
            "date_start": cls.today + timedelta(days=desde),
            "date_end": hasta is not None and cls.today + timedelta(days=hasta)})

    def test_personas_asignadas(self):
        """Principal y secundario vigente, una vez cada uno; ni vencidos ni archivados."""
        puesto = self.puesto.with_user(self.rrhh)
        action = puesto.action_open_occupants()
        personas = self.env["hr.employee"].with_user(self.rrhh).search(action["domain"])
        self.assertEqual(personas, self.principal | self.secundario)
        self.assertEqual(puesto.occupant_count, 2)

    def _boton(self):
        arch = self.env["hr.employee"].with_user(self.rrhh).get_view(
            self.env.ref("hr.view_employee_tree").id, "list")["arch"]
        return etree.fromstring(arch).xpath("//button[@name='action_register_departure']")

    def test_registrar_baja_desde_la_fila(self):
        self.assertTrue(self._boton())
        action = self.principal.with_user(self.rrhh).action_register_departure()
        departure = self.env[action["res_model"]].with_user(self.rrhh).with_context(**action["context"])
        with Form(departure, view=action["view_id"]) as form:
            self.assertEqual(form.employee_id, self.principal)
            form.date = self.today
            form.reason_id = self.env["hr.departure.reason"].search([], limit=1)
        self.assertEqual(form.record.state, "done")
        self.assertFalse(self.principal.active)

    def test_oficial_da_la_baja_desde_archivar_y_la_anula(self):
        """El Oficial no ve el contrato, pero la baja lo cierra y la anulación lo reabre."""
        self.principal.contract_date_start = "2020-01-02"
        self.env["hr.departure.wizard"].with_user(self.rrhh).with_context(
            employee_termination=True, active_ids=self.principal.ids).create({
                "departure_date": self.today}).action_register_departure()
        self.assertFalse(self.principal.active)
        self.assertEqual(self.principal.contract_date_end, self.today)
        self.principal.departure_ids.with_user(self.rrhh).action_cancel()
        self.assertTrue(self.principal.active)
        self.assertFalse(self.principal.contract_date_end)

    def test_oficial_no_desactiva_a_un_administrador_del_sistema(self):
        admin = new_test_user(self.env, login="admin_con_ficha", groups="base.group_system")
        self.principal.user_id = admin
        with self.assertRaises(UserError), self.cr.savepoint():
            self.env["hr.employee.departure"].with_user(self.rrhh).create({
                "employee_id": self.principal.id, "date": self.today, "remove_user": True,
                "reason_id": self.env["hr.departure.reason"].search([], limit=1).id})
        self.assertTrue(admin.active)

    def test_usuario_interno_no_ve_las_personas_del_puesto(self):
        interno = new_test_user(self.env, login="interno_puesto", groups="base.group_user")
        self.assertNotIn("occupant_count", self.env["hr.job"].with_user(interno).fields_get())
