from datetime import datetime
from sqlalchemy.orm import Session

from model import DiscountModel


def delete_discount(db: Session, discount_id: int):

    current_discount = (
        db.query(DiscountModel)
        .filter(
            DiscountModel.id == discount_id,
            DiscountModel.is_deleted == False
        )
        .first()
    )

    if current_discount is None:
        return None

    current_discount.is_deleted = True
    current_discount.deleted_at = datetime.now()

    db.commit()
    db.refresh(current_discount)

    return current_discount