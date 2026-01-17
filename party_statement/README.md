# Party Statement

Party Statement of Account App for ERPNext

## Installation

### Local Development

1. Clone this repository:
```bash
git clone https://github.com/[your-username]/party_statement
```

2. Move to your bench directory and run:
```bash
bench get-app party_statement [path-to-cloned-repo]
bench --site [site-name] install-app party_statement
bench --site [site-name] migrate
```

### From GitHub

1. Go to your bench directory and run:
```bash
bench get-app https://github.com/[your-username]/party_statement
bench --site [site-name] install-app party_statement
```

## Features

- Generate party statements for both customers and suppliers
- Track payment entries, invoices, and journal entries
- Calculate opening and closing balances
- Support for opening entries
- Custom naming series for customer and supplier statements

## License

MIT