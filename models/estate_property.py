from odoo import fields, models

class EstateProperty(models.Model):
    _inherit = "estate.property"

    def sell_property(self):
        res = super().sell_property()

        for record in self:
            self.env["account.move"].create({
                "partner_id": record.buyer_id.id,
                "move_type": "out_invoice",
                "invoice_line_ids": [
                    fields.Command.create({
                        "name": record.name,
                        "quantity": 1,
                        "price_unit": record.selling_price,
                    }),
                    fields.Command.create({
                        "name": "Admin Fee",
                        "quantity": 1,
                        "price_unit": 100.00,
                    })
                ]
            })

        return res
