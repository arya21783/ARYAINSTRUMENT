from datetime import datetime, timedelta
from typing import Optional
from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from jose import jwt, JWTError
from passlib.context import CryptContext
from pydantic import BaseModel
from sqlalchemy.orm import Session
from .database import Base, engine, get_db
from . import models

SECRET_KEY = "arya-instrument-secret"
ALGO = "HS256"
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

app = FastAPI(title="ARYA INSTRUMENT ERP+CRM")
app.mount('/static', StaticFiles(directory='app/static'), name='static')

Base.metadata.create_all(bind=engine)

class UserCreate(BaseModel):
    username: str
    password: str
    role: str

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


def hash_password(p): return pwd_context.hash(p)
def verify_password(p, h): return pwd_context.verify(p, h)

def create_token(data: dict):
    payload = data.copy()
    payload["exp"] = datetime.utcnow() + timedelta(hours=8)
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGO)

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGO])
        username = payload.get("sub")
    except JWTError:
        raise HTTPException(401, "Invalid token")
    user = db.query(models.User).filter_by(username=username).first()
    if not user: raise HTTPException(401, "User not found")
    return user

def require_roles(*roles):
    def checker(user=Depends(get_current_user)):
        if user.role not in roles:
            raise HTTPException(403, "Forbidden")
        return user
    return checker

@app.get('/')
def ui():
    return FileResponse('app/templates/index.html')

@app.post('/auth/register')
def register(data: UserCreate, db: Session = Depends(get_db), _=Depends(require_roles('Admin'))):
    user = models.User(username=data.username, password_hash=hash_password(data.password), role=data.role)
    db.add(user); db.commit(); db.refresh(user)
    return user

@app.post('/auth/login', response_model=Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(models.User).filter_by(username=form_data.username).first()
    if not user or not verify_password(form_data.password, user.password_hash):
        raise HTTPException(401, 'Invalid credentials')
    return Token(access_token=create_token({"sub": user.username, "role": user.role}))

@app.get('/dashboard')
def dashboard(_: models.User = Depends(get_current_user), db: Session = Depends(get_db)):
    return {
        "sales_total": sum(i.total for i in db.query(models.Invoice).all()),
        "stock_total_qty": sum(s.qty for s in db.query(models.StockItem).all()),
        "production_open": db.query(models.ProductionOrder).filter_by(status="planned").count(),
    }

def make_crud(name, model, role_read=("Admin","Sales","Production"), role_write=("Admin",)):
    @app.get(f"/{name}")
    def list_items(_: models.User = Depends(require_roles(*role_read)), db: Session = Depends(get_db)):
        return db.query(model).all()
    @app.post(f"/{name}")
    def create_item(payload: dict, _: models.User = Depends(require_roles(*role_write)), db: Session = Depends(get_db)):
        obj = model(**payload)
        db.add(obj); db.commit(); db.refresh(obj)
        return obj
    @app.put(f"/{name}/{{item_id}}")
    def update_item(item_id: int, payload: dict, _: models.User = Depends(require_roles(*role_write)), db: Session = Depends(get_db)):
        obj = db.query(model).get(item_id)
        if not obj: raise HTTPException(404, 'Not found')
        for k, v in payload.items(): setattr(obj, k, v)
        db.commit(); db.refresh(obj)
        return obj
    @app.delete(f"/{name}/{{item_id}}")
    def delete_item(item_id: int, _: models.User = Depends(require_roles(*role_write)), db: Session = Depends(get_db)):
        obj = db.query(model).get(item_id)
        if not obj: raise HTTPException(404, 'Not found')
        db.delete(obj); db.commit()
        return {"deleted": item_id}

make_crud("leads", models.Lead, role_write=("Admin","Sales"))
make_crud("customers", models.Customer, role_write=("Admin","Sales"))
make_crud("followups", models.FollowUp, role_write=("Admin","Sales"))
make_crud("quotations", models.Quotation, role_write=("Admin","Sales"))
make_crud("sales-orders", models.SalesOrder, role_write=("Admin","Sales"))
make_crud("invoices", models.Invoice, role_write=("Admin","Sales"))
make_crud("vendors", models.Vendor, role_write=("Admin",))
make_crud("purchase-orders", models.PurchaseOrder, role_write=("Admin",))
make_crud("stock-items", models.StockItem, role_write=("Admin","Production"))
make_crud("boms", models.BOM, role_write=("Admin","Production"))
make_crud("production-orders", models.ProductionOrder, role_write=("Admin","Production"))
make_crud("payments", models.Payment, role_write=("Admin",))
make_crud("ledger", models.LedgerEntry, role_write=("Admin",))
