from odoo import models,fields

class Prescription_line(models.Model):
    _name="clinic.retsept_line"
    _description="Qatorlar"

    retsept_id_line =fields.Many2one(comodel_name="clinic.retsept")
    medicine_ids=fields.One2many(comodel_name="clinic.medicine",inverse_name="retsept_line_id")

    doza= fields.Text(string="Dozalash miqdori")
    duration = fields.Char(string="Retsept Davomiylik")


