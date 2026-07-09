from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from schema import ShipmentUpdate
from shipment_service import update_shipment_service

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.put("/shipments/{shipment_id}")
def update_shipment(
    shipment_id: int,
    shipment_update: ShipmentUpdate,
    db: Session = Depends(get_db),
):
    return update_shipment_service(
        db,
        shipment_id,
        shipment_update,
    )
