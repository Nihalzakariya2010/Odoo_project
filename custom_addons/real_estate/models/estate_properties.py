from odoo import api, fields, models

class EstateProperty(models.Model):
    _name = 'estate.property'
    _description = 'Estate Property'

    name = fields.Char(string='Name', required=True)
    description = fields.Text(string='Description')
    postal_code = fields.Char(string='Postal Code', required=True)
    date_available = fields.Date(string='Date Available', required=True, copy=False, default=lambda self: fields.Date.today())
    expected_price = fields.Float(string='Expected Price', required=True)
    selling_price = fields.Float(string='Selling Price', required=True, readonly=True, copy=False)
    bedrooms = fields.Integer(string='Bedrooms', required=True, default=2)
    facades = fields.Integer(string='Facades')
    living_area = fields.Integer(string='Living Area (sqm)')
    garden = fields.Boolean(string='Garden')
    garage = fields.Boolean(string='Garage')
    garden_area = fields.Integer(string='Garden Area (sqm)')
    garden_orientation = fields.Selection([
        ('north', 'North'),
        ('south', 'South'),
        ('east', 'East'),
        ('west', 'West'),
    ], string="Garden Orientation")
    active = fields.Boolean(string='Active', default=True)
    state = fields.Selection([
        ('new', 'New'),
        ('offer_received', 'Offer Received'),
        ('offer_accepted', 'Offer Accepted'),
        ('sold', 'Sold'),
        ('canceled', 'Canceled'),
    ], string='Status', required=True, copy=False, default='new')