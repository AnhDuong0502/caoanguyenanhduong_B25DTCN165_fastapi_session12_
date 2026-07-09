from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from model import DiscountModel


def delete_discount_service(
    db: Session,
    discount_id: int,
):
    discount = db.query(DiscountModel).filter(DiscountModel.id == discount_id).first()

    if discount is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Mã giảm giá không tồn tại",
        )

    result = {
        "id": discount.id,
        "code": discount.code,
        "discount_percent": discount.discount_percent,
    }

    db.delete(discount)
    db.commit()

    return {
        "message": "Xóa mã giảm giá thành công",
        "data": result,
    }
