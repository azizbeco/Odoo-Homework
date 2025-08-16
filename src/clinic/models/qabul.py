from odoo import models,fields

class Qabul(models.Model):
    _name="clinic.qabul"
    _description="Qabul"

    name = fields.Char(string="Qabul nomi")
    date = fields.Date(string="Qabul sanasi")
    status= fields.Selection([
        ("yangi","Yangi"),
        ("tasdiqlangan","Tasdiqlangan"),
        ("tugallangan","Tugallangan"),
        ("bekor","Bekor qilingan")
    ])
    finish = fields.Text(string="bemor haqida malumotlar")
    doctor_id=fields.Many2one(comodel_name="clinic.doctor")
    patient_id=fields.Many2one(comodel_name="clinic.patient")
    retsept_ids = fields.One2many(comodel_name="clinic.retsept",inverse_name="retsept_qabul_id")



