from odoo import fields, models
from odoo.exceptions import UserError


class EstatePropertyOffer(models.Model):
    _name = "estate.property.offer"
    _description = "Estate Property Offers"

    price = fields.Float()
    partner_id = fields.Many2one("res.partner", required=True)
    property_id = fields.Many2one("estate.property", required=True)
    status = fields.Selection(
        selection=[('accepted', 'Accepted'), ('refused', 'Refused')],
        copy=False,
    )

    _check_offer_price = models.Constraint(
        'CHECK(price > 0)',
        'The offer price must be strictly positive',
    )

    def accept_property(self):
        for offer in self:
            if 'accepted' in offer.property_id.offer_ids.mapped('status'):
                raise UserError("An offer has already been accepted for this property!")
            offer.status = 'accepted'
            offer.property_id.write({
                'buyer_id': offer.partner_id.id,
                'selling_price': offer.price,
                'state': 'offer_accepted',
            })
        return True

    def refuse_property(self):
        for offer in self:
            if offer.status == 'accepted':
                raise UserError("Accepted properties cannot be refused!")
            offer.status = 'refused'
        return True
