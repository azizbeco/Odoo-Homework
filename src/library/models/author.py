from odoo import models,fields

class Author(models.Model):
    _name="library.author"
    _description = "Author"

    name=fields.Char()
    author_id=fields.one2many(comodel_name="library.book",inverse_name="book_id")