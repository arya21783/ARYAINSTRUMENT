-- PostgreSQL schema (generated from SQLAlchemy models)
CREATE TABLE users (id SERIAL PRIMARY KEY, username VARCHAR(64) UNIQUE NOT NULL, password_hash VARCHAR(255) NOT NULL, role VARCHAR(32) NOT NULL);
CREATE TABLE leads (id SERIAL PRIMARY KEY, name VARCHAR(128) NOT NULL, company VARCHAR(128), status VARCHAR(64), assigned_to INTEGER REFERENCES users(id));
CREATE TABLE customers (id SERIAL PRIMARY KEY, name VARCHAR(128) NOT NULL, email VARCHAR(128), phone VARCHAR(32));
CREATE TABLE followups (id SERIAL PRIMARY KEY, lead_id INTEGER NOT NULL REFERENCES leads(id), notes TEXT, next_date TIMESTAMP);
CREATE TABLE vendors (id SERIAL PRIMARY KEY, name VARCHAR(128) NOT NULL, contact VARCHAR(128));
CREATE TABLE quotations (id SERIAL PRIMARY KEY, customer_id INTEGER NOT NULL REFERENCES customers(id), amount FLOAT, status VARCHAR(64));
CREATE TABLE sales_orders (id SERIAL PRIMARY KEY, customer_id INTEGER NOT NULL REFERENCES customers(id), total FLOAT, status VARCHAR(64));
CREATE TABLE invoices (id SERIAL PRIMARY KEY, sales_order_id INTEGER NOT NULL REFERENCES sales_orders(id), total FLOAT, paid_status VARCHAR(64));
CREATE TABLE purchase_orders (id SERIAL PRIMARY KEY, vendor_id INTEGER NOT NULL REFERENCES vendors(id), total FLOAT, status VARCHAR(64));
CREATE TABLE stock_items (id SERIAL PRIMARY KEY, sku VARCHAR(64) UNIQUE NOT NULL, name VARCHAR(128) NOT NULL, qty FLOAT);
CREATE TABLE boms (id SERIAL PRIMARY KEY, product_name VARCHAR(128) NOT NULL, component VARCHAR(128) NOT NULL, quantity FLOAT);
CREATE TABLE production_orders (id SERIAL PRIMARY KEY, product_name VARCHAR(128) NOT NULL, quantity FLOAT, status VARCHAR(64));
CREATE TABLE payments (id SERIAL PRIMARY KEY, invoice_id INTEGER NOT NULL REFERENCES invoices(id), amount FLOAT, method VARCHAR(64));
CREATE TABLE ledger_entries (id SERIAL PRIMARY KEY, account VARCHAR(128) NOT NULL, entry_type VARCHAR(16) NOT NULL, amount FLOAT, created_at TIMESTAMP);
