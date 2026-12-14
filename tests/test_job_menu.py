"""@file
Tests del acceso de RR. HH. al catálogo de puestos desde Empleados (issue #15): el menú lo ve RR. HH. sin ser
administrador, no lo ve un usuario interno, y la lista muestra los puestos del grupo y los de las empresas
permitidas.
"""
from odoo.tests import TransactionCase, new_test_user, tagged


@tagged("post_install", "-at_install")
class TestJobMenu(TransactionCase):
    """Menú *Empleados › Puestos* y su acción."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.menu = cls.env.ref("hr_crucianelli.hr_job_menu")
        cls.empresa = cls.env.company
        cls.otra = cls.env["res.company"].create({"name": "Empresa B"})
        Job = cls.env["hr.job"]
        cls.del_grupo = Job.create({"name": "Soldador"})
        cls.de_la_empresa = Job.create({"name": "Pañolero", "company_id": cls.empresa.id})
        cls.de_otra = Job.create({"name": "Vendedor", "company_id": cls.otra.id})
        cls.rrhh = new_test_user(cls.env, login="rrhh_oficial_puestos", groups="hr.group_hr_user")
        cls.interno = new_test_user(cls.env, login="interno_puestos", groups="base.group_user")

    def _ve_menu(self, user):
        return self.menu.id in self.env["ir.ui.menu"].with_user(user)._visible_menu_ids()

    def test_rrhh_ve_el_menu_sin_ser_administrador(self):
        self.assertFalse(self.rrhh.has_group("hr.group_hr_manager"))
        self.assertTrue(self._ve_menu(self.rrhh))

    def test_usuario_interno_no_ve_el_menu(self):
        self.assertFalse(self._ve_menu(self.interno))

    def test_lista_puestos_del_grupo_y_de_sus_empresas(self):
        """La acción usa el modelo estándar: las reglas multiempresa de `hr.job` siguen valiendo."""
        action = self.env["ir.actions.act_window"]._for_xml_id("hr_crucianelli.hr_job_action")
        self.assertEqual(action["res_model"], "hr.job")
        nombres = [self.del_grupo.name, self.de_la_empresa.name, self.de_otra.name]
        visibles = self.env["hr.job"].with_user(self.rrhh).search([("name", "in", nombres)])
        self.assertEqual(visibles, self.del_grupo | self.de_la_empresa)
