from odoo import models,fields


class Product(models.Model):
    _name = "ecommerce2.product"
    _description = "Product"

    name = fields.Char(string="product name")
    category_id =fields.Many2one("ecommerce.category")
