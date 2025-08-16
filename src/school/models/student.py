from odoo import models,fields

class Student(models.Model):
    _name = "school.student"
    _description = "Talaba malumoti"

    name = fields.Char(string="ism")
    description = fields.Text(sting="Qo'shimcha izoh")