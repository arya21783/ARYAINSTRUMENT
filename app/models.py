from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Float, ForeignKey, Text
from sqlalchemy.orm import relationship
from .database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(64), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(32), nullable=False)

class Lead(Base):
    __tablename__ = "leads"
    id = Column(Integer, primary_key=True)
    name = Column(String(128), nullable=False)
    company = Column(String(128))
    status = Column(String(64), default="new")
    assigned_to = Column(Integer, ForeignKey("users.id"))

class Customer(Base):
    __tablename__ = "customers"
    id = Column(Integer, primary_key=True)
    name = Column(String(128), nullable=False)
    email = Column(String(128))
    phone = Column(String(32))

class FollowUp(Base):
    __tablename__ = "followups"
    id = Column(Integer, primary_key=True)
    lead_id = Column(Integer, ForeignKey("leads.id"), nullable=False)
    notes = Column(Text)
    next_date = Column(DateTime)

class Vendor(Base):
    __tablename__ = "vendors"
    id = Column(Integer, primary_key=True)
    name = Column(String(128), nullable=False)
    contact = Column(String(128))

class Quotation(Base):
    __tablename__ = "quotations"
    id = Column(Integer, primary_key=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)
    amount = Column(Float, default=0)
    status = Column(String(64), default="draft")

class SalesOrder(Base):
    __tablename__ = "sales_orders"
    id = Column(Integer, primary_key=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)
    total = Column(Float, default=0)
    status = Column(String(64), default="open")

class Invoice(Base):
    __tablename__ = "invoices"
    id = Column(Integer, primary_key=True)
    sales_order_id = Column(Integer, ForeignKey("sales_orders.id"), nullable=False)
    total = Column(Float, default=0)
    paid_status = Column(String(64), default="unpaid")

class PurchaseOrder(Base):
    __tablename__ = "purchase_orders"
    id = Column(Integer, primary_key=True)
    vendor_id = Column(Integer, ForeignKey("vendors.id"), nullable=False)
    total = Column(Float, default=0)
    status = Column(String(64), default="open")

class StockItem(Base):
    __tablename__ = "stock_items"
    id = Column(Integer, primary_key=True)
    sku = Column(String(64), unique=True, nullable=False)
    name = Column(String(128), nullable=False)
    qty = Column(Float, default=0)

class BOM(Base):
    __tablename__ = "boms"
    id = Column(Integer, primary_key=True)
    product_name = Column(String(128), nullable=False)
    component = Column(String(128), nullable=False)
    quantity = Column(Float, default=0)

class ProductionOrder(Base):
    __tablename__ = "production_orders"
    id = Column(Integer, primary_key=True)
    product_name = Column(String(128), nullable=False)
    quantity = Column(Float, default=0)
    status = Column(String(64), default="planned")

class Payment(Base):
    __tablename__ = "payments"
    id = Column(Integer, primary_key=True)
    invoice_id = Column(Integer, ForeignKey("invoices.id"), nullable=False)
    amount = Column(Float, default=0)
    method = Column(String(64), default="bank")

class LedgerEntry(Base):
    __tablename__ = "ledger_entries"
    id = Column(Integer, primary_key=True)
    account = Column(String(128), nullable=False)
    entry_type = Column(String(16), nullable=False)
    amount = Column(Float, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
