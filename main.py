from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from UserService import delete_discount

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.delete("/discounts/{discount_id}")
def remove_discount(discount_id: int, db: Session = Depends(get_db)):

    deleted_discount = delete_discount(db, discount_id)

    if deleted_discount is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Discount not found"
        )

    return {
        "message": "Xóa thành công",
        "data": deleted_discount
    }