#uvicorn books:app --reload

from fastapi import Body, FastAPI, HTTPException
import typing

app = FastAPI()

BOOKS = [
    {'title': 'Title One', 'author': 'Author One', 'category': 'science'},
    {'title': 'Title Two', 'author': 'Author Two', 'category': 'science'},
    {'title': 'Title Three', 'author': 'Author Three', 'category': 'history'},
    {'title': 'Title Four', 'author': 'Author Four', 'category': 'math'},
    {'title': 'Title Five', 'author': 'Author Five', 'category': 'math'},
    {'title': 'Title Six', 'author': 'Author Two', 'category': 'math'}
]

## Test API
@app.get("/test")
async def test_api(location: str):
    '''
    This is the test API endpoint. You can use this to test if your app is working fine or not.
    '''
    if location.casefold() == "pune":
        return {"message": "App is working fine"}
    else:
        raise HTTPException(status_code=400, detail=f"App is not for {location} Location")

# Return all the books
@app.get("/books")
async def read_all_books():
    return BOOKS

@app.get("/books/{book_title}")
async def read_param_book(book_title: str):
    return [book for book in BOOKS if book.get('title').casefold() == book_title.casefold()]


@app.get("/books/")
async def read_category_by_query(category: str):
    return [book for book in BOOKS if book.get('category').casefold() == category.casefold()]

# Using path and query parameters together
# to search by author and category
@app.get("/books/{book_author}/")
async def read_author_category_by_query(book_author: str, category: str):
    return [book for book in BOOKS if book.get('category').casefold() == category.casefold() and book.get('author').casefold() == book_author.casefold()]


# requires the import of body as we'll send something along with the request -- from fastapi import Body
@app.post("/books/create_book")
async def new_book(newbook=Body()):
    BOOKS.append(newbook[1])
    return True

@app.put("/books/update_book")
async def update_book(updated_book=Body()):
    for i in range(len(BOOKS)):
        if BOOKS[i]['title'].casefold() == updated_book['title'].casefold():
            BOOKS[i] = updated_book
            return True
    return False


@app.delete("/books/delete_book/{book_title}")
async def delete_book(book_title: str):
    for book in range(len(BOOKS)):
        if BOOKS[book]['title'].casefold() == book_title.casefold():
            del BOOKS[book]
            return True
    raise HTTPException(status_code=404, detail=f'No book with the title {book_title}')