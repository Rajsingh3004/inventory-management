from fastapi.middleware.cors import CORSMiddleware  # Browser security (CORS) handle karne ke liye
from schemas import ProductCreate, ProductResponse  # Data validation rules import kiye
from fastapi import FastAPI, Depends                # Main framework aur dependency system
from sqlalchemy.orm import Session                  # Database session ki typing ke liye
from database import engine, SessionLocal           # DB connection aur engine import kiya
import models                                       # Database tables (Models) import kiye

# Ye line database mein tables create karti hai agar pehle se na bani ho
models.Base.metadata.create_all(bind=engine)

app = FastAPI() # FastAPI ka main object banaya

# CORS Setup: Taaki frontend (React) is API se bina kisi error ke baat kar sake
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Sirf is URL ko permission di
    allow_credentials=True,
    allow_methods=["*"],                      # Saare methods (GET, POST, etc.) allow kiye
    allow_headers=["*"],                      # Saare headers allow kiye
)

# Database connection manage karne ka function (Dependency)
def get_db():
    db = SessionLocal()                       # Ek naya DB session khola
    try:
        yield db                              # API function ko session diya
    finally:
        db.close()                            # Request khatam hone par connection band kiya

# Home route: API check karne ke liye
@app.get("/")
def home():
    return {"message": "Inventory API Running"}

# Naya product create karne ke liye
@app.post("/products")
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    # Frontend se aaye data ko database model mein convert kiya
    new_product = models.Product(**product.dict())
    db.add(new_product)                       # Staging area mein add kiya
    db.commit()                               # Database mein permanently save kiya
    db.refresh(new_product)                   # DB se generated ID wapas fetch ki
    return new_product                        # Naya product wapas bhej diya

# Saare products ki list lane ke liye
@app.get("/products", response_model=list[ProductResponse])
def get_products(db: Session = Depends(get_db)):
    # Query karke saare products fetch kiye
    return db.query(models.Product).all()

# Product delete karne ke liye ID ke zariye
@app.delete("/products/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    # Pehle check kiya ki wo product exists karta hai ya nahi
    product = db.query(models.Product).filter(models.Product.id == product_id).first()
    
    if not product:
        return {"error": "Product not found"}
    
    db.delete(product)                        # Delete command di
    db.commit()                               # Transaction finalize kiya
    
    return {"message": "Product deleted successfully"}

# Product ki details update karne ke liye
@app.put("/products/{product_id}")
def update_product(product_id: int, product: ProductCreate, db: Session = Depends(get_db)):
    # Pehle purana product dhoonda
    existing_product = db.query(models.Product).filter(models.Product.id == product_id).first()

    if not existing_product:
        return {"error": "Product not found"}

    # Purani fields ko nayi values se replace kiya
    existing_product.name = product.name
    existing_product.price = product.price
    existing_product.description = product.description
    existing_product.quantity = product.quantity

    db.commit()                               # Update save kiya
    db.refresh(existing_product)              # Updated data wapas fetch kiya

    return existing_product                   # Response mein updated data bheja