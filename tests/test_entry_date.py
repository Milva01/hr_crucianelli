"""@file
Tests de los dos roles de RR. HH.: el Oficial carga la fecha de ingreso y no ve el sueldo.
"""
from datetime import date

from lxml import etree

from odoo.exceptions import AccessError
from odoo.tests import Form, TransactionCase, new_test_user, tagged


@tagged("post_install", "-at_install")
class TestEntryDate(TransactionCase):
    """La fecha de ingreso, abierta al Oficial sin el resto del contrato."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.oficial = new_test_user(cls.env, login="rrhh_oficial", groups="hr.group_hr_user")
        cls.jefe = new_test_user(cls.env, login="rrhh_jefe", groups="hr.group_hr_manager")
        cls.interno = new_test_user(cls.env, login="interno_ingreso", groups="base.group_user")
        cls.empleado = cls.env["hr.employee"].create(
            {"name": "Persona inventada", "contract_date_start": "2020-03-02", "wage": 1000})

    def test_oficial_lee_y_edita_en_la_ficha(self):
        ficha = self.empleado.with_user(self.oficial)
        with Form(ficha) as form:
            self.assertEqual(form.entry_date, "2020-03-02")
            form.entry_date = "2021-05-10"
            form.legajo = 4321
        self.assertEqual(self.empleado.contract_date_start, date(2021, 5, 10))
        self.assertEqual(self.empleado.legajo, 4321)
        self.assertEqual(self.empleado.wage, 1000)

    def test_oficial_da_un_alta_con_fecha(self):
        with Form(self.env["hr.employee"].with_user(self.oficial)) as form:
            form.name = "Alta inventada"
            form.entry_date = "2026-11-02"
        self.assertEqual(form.record.sudo().contract_date_start, date(2026, 11, 2))

    def test_oficial_busca_por_fecha(self):
        Employee = self.env["hr.employee"].with_user(self.oficial)
        self.assertIn(self.empleado, Employee.search([("entry_date", "<", "2020-04-01")]))
        self.assertNotIn(self.empleado, Employee.search([("entry_date", ">", "2020-04-01")]))

    def test_oficial_no_ve_el_sueldo(self):
        ficha = self.empleado.with_user(self.oficial)
        for campo in ("wage", "contract_wage", "contract_date_start"):
            with self.assertRaises(AccessError):
                ficha.read([campo])
        with self.assertRaises(AccessError):
            ficha.version_id.read(["wage"])
        with self.assertRaises(AccessError):
            ficha.write({"wage": 2000})

    def test_cada_rol_ve_la_fecha_una_sola_vez(self):
        for usuario, visible, oculto in (
            (self.oficial, "entry_date", "contract_date_start"),
            (self.jefe, "contract_date_start", "entry_date"),
        ):
            arch = self.env["hr.employee"].with_user(usuario).get_view(
                self.env.ref("hr.view_employee_form").id, "form")["arch"]
            campos = etree.fromstring(arch).xpath("//field/@name")
            self.assertIn(visible, campos)
            self.assertNotIn(oculto, campos)
            self.assertEqual(campos.count("legajo"), 1)

    def test_jefe_ve_el_sueldo(self):
        self.assertEqual(self.empleado.with_user(self.jefe).wage, 1000)

    def test_usuario_interno_no_ve_la_fecha(self):
        with self.assertRaises(AccessError):
            self.empleado.with_user(self.interno).read(["entry_date"])
