# Real Estate (`estate`)

Odoo module for managing real estate properties, property types, tags, and buyer offers.

## Models

| Model | Purpose |
|---|---|
| `estate.property` | Properties with expected/selling price, bedrooms, garden, garage, state |
| `estate.property.type` | Property categories (house, apartment, ...) |
| `estate.property.tag` | Free tags applied to properties |
| `estate.property.offer` | Offers submitted by buyers, with accept/refuse workflow |
| `res.users` | Extended with the properties assigned to a salesperson |

## Requirements

- Odoo 19.0
- Depends on: `base`

## Installation

Copy the `estate` folder into your Odoo addons path, then:

```bash
./odoo-bin -c odoo.conf -u estate -d <database>
```

Or update the apps list from the Odoo UI and install **Real Estate**.

## License

LGPL-3
