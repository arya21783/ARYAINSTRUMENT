# ARYA INSTRUMENT ERP + CRM

FastAPI + PostgreSQL multi-user ERP/CRM starter.

## Modules
- CRM: Leads, Customers, Follow-ups
- Sales: Quotation, Orders, Invoices
- Purchase: Vendors, Purchase Orders
- Inventory: Stock items
- Manufacturing: BOM, Production Orders
- Accounts: Payments, Ledger

## Run
```bash
pip install -r requirements.txt
export DATABASE_URL=postgresql+psycopg2://postgres:postgres@localhost:5432/arya_erp
uvicorn app.main:app --reload
```

## Auth and Roles
- Login: `POST /auth/login` (OAuth2 password form)
- Register users: `POST /auth/register` (Admin only)
- Roles: `Admin`, `Sales`, `Production`

## API endpoints
- Dashboard: `GET /dashboard`
- CRM: `/leads`, `/customers`, `/followups`
- Sales: `/quotations`, `/sales-orders`, `/invoices`
- Purchase: `/vendors`, `/purchase-orders`
- Inventory: `/stock-items`
- Manufacturing: `/boms`, `/production-orders`
- Accounts: `/payments`, `/ledger`

Each resource has CRUD endpoints: `GET /resource`, `POST /resource`, `PUT /resource/{id}`, `DELETE /resource/{id}`.

## UI
- Basic HTML dashboard at `/`
- API docs at `/docs`

## Database schema
See `database_schema.sql`.
