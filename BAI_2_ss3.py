from fastapi import FastAPI

app = FastAPI()



books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Lê Minh Thu",
        "category": "programming",
        "year": 2022,
        "is_available": True
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Phạm Lan Hồng",
        "category": "web",
        "year": 2021,
        "is_available": True
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Lê Minh Huyền",
        "category": "database",
        "year": 2020,
        "is_available": False
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Lê Ánh Linh",
        "category": "programming",
        "year": 2008,
        "is_available": False
    },
    {
        "id": 5,
        "title": "Computer Network",
        "author": "Vũ Hồng Vân",
        "category": "network",
        "year": 2019,
        "is_available": False
    }
]

@app.get("/health")
def system_check():
    return {
        "message": "Library API is running"
            }
        

@app.get("/books")
def display_books():
    if len(books) == 0:
        return{
            "message" : "Hiện đang không có sách"
        }
    else:
        return books
    
@app.get("/books/borrowed")
def display_borrowed_books():
    borrowed = []
    for book in books:
        if book["is_available"] == False:
            borrowed.append(book)

    if len(borrowed) == 0:
        return{
            "message" : "Không có sách nào đang được mượn",
            "data" : []
        }
    else:
        return{
            "message" : "Danh sách ",
            "data" : borrowed
        }
