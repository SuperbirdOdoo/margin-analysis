# Copyright 2023 Carlos Dauden - Tecnativa
# Copyright 2023 Sergio Teruel - Tecnativa
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo import api, fields, models

from odoo.addons.sale_margin.models.sale_order import SaleOrder as SaleMarginOrder


class SaleOrder(models.Model):
    _name = "sale.order"
    _inherit = ["sale.order", "product.cost.security.mixin"]

    margin = fields.Monetary(groups="product_cost_security.group_product_cost")
    margin_percent = fields.Float(groups="product_cost_security.group_product_cost")

    @api.depends_context("uid")
    def _compute_extra_total_fields(self):
        if not self.has_field_access(self._fields["margin"], "read"):
            # Odoo 20 adds the margin to the shared order totals in sale_margin.
            return super(SaleMarginOrder, self)._compute_extra_total_fields()
        return super()._compute_extra_total_fields()


class SaleOrderLine(models.Model):
    _name = "sale.order.line"
    _inherit = ["sale.order.line", "product.cost.security.mixin"]

    margin = fields.Float(groups="product_cost_security.group_product_cost")
    margin_percent = fields.Float(groups="product_cost_security.group_product_cost")
    purchase_price = fields.Float(groups="product_cost_security.group_product_cost")
