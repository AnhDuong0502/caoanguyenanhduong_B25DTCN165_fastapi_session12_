from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from discount_service import delete_discount_service

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.delete("/discounts/{discount_id}")
def delete_discount(
    discount_id: int,
    db: Session = Depends(get_db),
):
    return delete_discount_service(
        db,
        discount_id,
    )
