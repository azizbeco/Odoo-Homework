from odoo import models,fields

class Book(models.Model):
    _name="library.book"
    _description="Kitoblar"

    name = fields.Char()
    book_id = fields.Many2one(comodel_name="library.author")


