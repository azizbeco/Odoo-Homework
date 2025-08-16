from pkg_resources import require

from odoo import models,fields

class Patient(models.Model):
    _name = "clinic.patient"
    _description = "Bemor"

    name = fields.Char(required=True,string="To'liq ism", help="Bemor  to'liq ismi")
    birth_date =fields.Date(string="Tug'ilgan sana ",required=True)
    gender = fields.Selection([
        ("male","Male"),
        ("female","Female")
    ],required=True)
    email = fields.Char(String="Elektron Manzil",required=True)
    insurance_number=fields.Integer(help="Sug'urta raqamini kiriting")
    address=fields.Text(String="Address")
    alergiya=fields.Text(String="Alergiyalar ro'yxati")
    emergency_name=fields.Char(String="Favqulotta odam ismi")
    emergency_call =fields.Integer(String="Favqulotta qo'ng'irot")

    patient_qabul_ids=fields.One2many(comodel_name="clinic.qabul",inverse_name="patient_id")




