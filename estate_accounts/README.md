# Real Estate Accounts (`estate_accounts`)

Accounting bridge for the [`estate`](../estate) module. When a property is sold, a customer invoice is generated automatically.

## What it does

Extends `estate.property` so that selling a property creates an `account.move` (customer invoice) for the buyer, with two lines: the property at its selling price, and a fixed `Admin Fee`.

## Requirements

- Odoo 19.0
- Depends on: `estate`, `account`

## Installation

Put this repository on your Odoo addons path (`estate` is in it too), then:

```bash
./odoo-bin -c odoo.conf -u estate_accounts -d <database>
```

Or update the apps list from the Odoo UI and install **Real Estate Accounts**.

## License

LGPL-3
