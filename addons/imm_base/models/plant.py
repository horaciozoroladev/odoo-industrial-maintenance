from odoo import fields, models


class IndustrialPlant(models.Model):
    _name = "imm.plant"
    _description = "Industrial Plant"
    _order = "name asc"

    name = fields.Char(
        string="Plant Name",
        required=True,
    )

    code = fields.Char(
        string="Plant Code",
        required=True,
    )

    company_id = fields.Many2one(
        comodel_name="res.company",
        string="Company",
        required=True,
        default=lambda self: self.env.company,
        ondelete="restrict",
    )

    description = fields.Text(
        string="Description",
    )

    active = fields.Boolean(
        default=True,
    )
