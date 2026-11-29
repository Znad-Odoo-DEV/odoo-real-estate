# Real Estate for Odoo 19

Two Odoo 19 modules for real estate agencies, built by following Odoo's official
developer tutorial ([Server Framework 101](https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101.html)).

| Module | What it does | Depends on |
|---|---|---|
| [`estate`](estate) | Properties, property types and tags, buyer offers with an accept/refuse workflow, the salesperson's properties on the user | `base` |
| [`estate_accounts`](estate_accounts) | Selling a property raises the buyer's customer invoice: the property at its selling price and a fixed admin fee | `estate`, `account` |

## Install

```bash
git clone -b 19.0 https://github.com/Znad-Odoo-DEV/odoo-real-estate.git
```

Add the cloned folder to your `addons_path`, update the apps list and install
**Real Estate**, then **Real Estate Accounts** if you invoice the sales.

`estate_accounts` was first published as its own repository, which is now archived.

## License

LGPL-3. See [LICENSE](LICENSE).
