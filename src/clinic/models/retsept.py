from odoo import models,fields

class Prescription(models.Model):
    _name="clinic.retsept"
    _description="Retsept"

    retsept_qabul_id = fields.Many2one(comodel_name="clinic.qabul")
    registration_date=fields.Datetime(defoult=fields.Datetime.now(),readonly=True)
    retsept_doctor_id = fields.Many2one(comodel_name="clinic.doctor")
    base_info = fields.Text(string="Ko'rsatmalar")

    retsept_qatori_id=fields.One2many(comodel_name="clinic.retsept_line",inverse_name="retsept_id_line")

