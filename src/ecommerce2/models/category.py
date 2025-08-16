from odoo import models,fields

class Category(models.Model):
    _name="ecommerce.category"
    _description="Category"

    name = fields.Char()
