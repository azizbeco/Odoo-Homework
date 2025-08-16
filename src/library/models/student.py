from odoo import models,fields

class Student(models.Model):
    _name="library.student"
    _description="Category"

    name = fields.Char()
    book_ids=fields.Many2many(comodel_name="library.book")