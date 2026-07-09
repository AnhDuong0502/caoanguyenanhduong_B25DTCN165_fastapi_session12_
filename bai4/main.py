from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from student_service import delete_student_service

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.delete("/students/{student_id}")
def delete_student(
    student_id: int,
    db: Session = Depends(get_db),
):
    return delete_student_service(
        db,
        student_id,
    )
