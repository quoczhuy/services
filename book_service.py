from sqlalchemy.orm import Session
from models.book_model import BookModel
from schemas.book_schema import BookCreateSchema, BookUpdateSchema

def get_all_books(db: Session):
    # Lấy toàn bộ sách trong bảng
    return db.query(BookModel).all()

def get_book_by_id(db: Session, book_id: int):
    # Tìm 1 cuốn sách theo id
    return db.query(BookModel).filter(BookModel.id == book_id).first()

def create_book(db: Session, book_in: BookCreateSchema):
    # Tạo object sách mới
    new_book = BookModel(**book_in.model_dump())
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book

def update_book(db: Session, book_id: int, book_in: BookUpdateSchema):
    # 1. Tìm sách cần cập nhật
    db_book = get_book_by_id(db, book_id)
    if not db_book:
        return None
    
    # 2. Cập nhật các trường được gửi lên (exclude_unset=True bỏ qua các trường None)
    update_data = book_in.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_book, key, value)
        
    db.commit()
    db.refresh(db_book)
    return db_book

def delete_book(db: Session, book_id: int):
    # 1. Tìm sách cần xóa
    db_book = get_book_by_id(db, book_id)
    if db_book:
        # 2. Nếu có thì xóa
        db.delete(db_book)
        db.commit()
    return db_book