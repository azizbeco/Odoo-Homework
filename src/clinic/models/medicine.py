from odoo import models,fields

class Medicine(models.Model):
    _name="clinic.medicine"
    _description="Medicine"

    name = fields.Char(string="Dori nomi")
    dozalash = fields.Char(string="Dozalash miqdori")
    description=fields.Text(string="Tavsif")
    ishlab_chiqaruvchi =fields.Char(string="Ishlab chiqaruvchi")

    retsept_line_id = fields.Many2one(comodel_name="clinic.retsept_line")

