from odoo import api, fields, models

class EstateProperties(models.Model):
    _name = 'estate.properties'
    _description = 'Estate description'

    property_name = fields.Char(string='property Name',required=True)
    description = fields.Char(string='description')
    postal_code = fields.Char(string='postal code',required=True)
    date_available = fields.Date(string='date available',required=True)
    expected_price = fields.Float(string='expected price',required=True)
    selling_price = fields.Float(string='selling price',required=True)
    bedrooms = fields.Integer(string='bedrooms',required=True)
    facades = fields.Integer(string='facades')
    living_area = fields.Integer(string='living area')
    garden = fields.Boolean(string='garden')
    garage = fields.Boolean(string='garage')
    garden_area = fields.Integer(string='garden area')
    garden_orientation = fields.Selection([  ('north', 'North'),('south', 'South'),('east', 'East'),('west', 'West'),],string="Garden Orientation")