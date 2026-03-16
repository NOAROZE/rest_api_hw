from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

class Book(BaseModel):
    title: Optional[str] = None
    author: Optional[str]  = None
    year: Optional[int]  = None
    description: Optional[str]  = None


app = FastAPI()
auto_increment = 3
books = [
    {"id": 1, "title": "The Hobbit", "author": "J.R.R. Tolkien", "year": 1937, "description": "Fantasy novel"},
    {"id": 2, "title": "1984", "author": "George Orwell", "year": 1949, "description": "Dystopian novel"},
    {"id": 3, "title": "Clean Code", "author": "Robert C. Martin", "year": 2008, "description": "Software dev practices"}
]

@app.get("/books")
def get_items():
    return books

@app.get("/books/{book_id}")
def get_book_by_id(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book
    raise HTTPException(status_code=404, detail=f"Book id={book_id} not found")

@app.post("/books")
def add_book(book: Book):
    global auto_increment
    auto_increment += 1
    new_book = {
        "id": auto_increment,
        "title": book.title,
        "author": book.author,
        "year": book.year,
        "description": book.description
    }
    books.append(new_book)
    return {"message": "Book created", "book": new_book}


@app.put("/books/{book_id}")
def replace_book(book_id: int, book: Book):
    for i in range(len(books)):
        if books[i]["id"] == book_id:
            books[i] = {
                "id": book_id,
                "title": book.title,
                "author": book.author,
                "year": book.year,
                "description": book.description
            }
            return books[i]
    raise HTTPException(status_code=404, detail=f"Book not found")

@app.patch("/books/{book_id}")
def update_book(book_id: int, book: Book):
    for i in books:
        if i["id"] == book_id:
            if book.title is not None:
                i["title"] = book.title
            if book.author is not None:
                i["author"] = book.author
            if book.year is not None:
                i["year"] = book.year
            if book.description is not None:
                i["description"] = book.description
            return i
    raise HTTPException(status_code=404, detail=f"Book not found")

@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            return {"message": "Book deleted", "book": book}
    raise HTTPException(status_code=404, detail="Book not found")
