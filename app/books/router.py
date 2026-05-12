from fastapi import APIRouter, Depends
from app.core.dependencies import rate_limiter_dependency

router = APIRouter(prefix="/books", tags=["Books"])


@router.get("/", dependencies=[Depends(rate_limiter_dependency)])
async def get_books():
    return {"books": []}


@router.get("/{book_id}", dependencies=[Depends(rate_limiter_dependency)])
async def get_book(book_id: str):
    return {"book_id": book_id}


@router.post("/", dependencies=[Depends(rate_limiter_dependency)])
async def create_book():
    return {"message": "Book created"}


@router.delete("/{book_id}", dependencies=[Depends(rate_limiter_dependency)])
async def delete_book(book_id: str):
    return {"message": f"Book {book_id} deleted"}