from odoo import models,fields

class Doctor(models.Model):
    _name="clinic.doctor"
    _description="Doctor"

    name=fields.Char(string="Fullname",required=True)
    specialty =fields.Char(string="Mutaxasislik",required=True)
    work_schedule=fields.Char(string="Ish grafigi",required=True)
    kabinet_number=fields.Integer(string="Kabinet qarami",required=True)
    experience=fields.Text(string="Tajriba")

    qabul_ids=fields.One2many(comodel_name="clinic.qabul",inverse_name="doctor_id")
    retsept_id = fields.One2many(comodel_name="clinic.retsept",inverse_name="retsept_doctor_id")


