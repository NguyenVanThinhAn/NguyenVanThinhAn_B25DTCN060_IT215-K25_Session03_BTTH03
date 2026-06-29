from fastapi import FastAPI

books = [
    {
        "id": 1,
        "title": "Những người khốn khổ",
        "author": "Victor Hugo",
        "category": "novel",
        "year": 1862,
        "is_available": True,
    },
    {
        "id": 2,
        "title": "Clean Code",
        "author": "Robert C. Martin",
        "category": "programming",
        "year": 2008,
        "is_available": False,
    },
    {
        "id": 3,
        "title": "Fluent Python",
        "author": "Luciano Ramalho",
        "category": "programming",
        "year": 2015,
        "is_available": True,
    },
    {
        "id": 4,
        "title": "Computer Networking Basics",
        "author": "Andrew S. Tanenbaum",
        "category": "network",
        "year": 2003,
        "is_available": True,
    },
    {
        "id": 5,
        "title": "Database System Concepts",
        "author": "Abraham Silberschatz",
        "category": "database",
        "year": 2010,
        "is_available": False,
    },
    {
        "id": 6,
        "title": "Modern Web Development",
        "author": "John Doe",
        "category": "web",
        "year": 2021,
        "is_available": True,
    },
    {
        "id": 7,
        "title": "Sapiens",
        "author": "Yuval Noah Harari",
        "category": "history",
        "year": 2011,
        "is_available": True,
    },
    {
        "id": 8,
        "title": "You Don't Know JS",
        "author": "Kyle Simpson",
        "category": "programming",
        "year": 2015,
        "is_available": True,
    },
]

app = FastAPI()

@app.get("/books/statistics")
def books_statistics():
    result = {}
    result["total_books"] = len(books)
    result["available_books"] = len([book for book in books if book["is_available"]])
    result["borrowed_books"] = len([book for book in books if not book["is_available"]])
    return result

@app.get("/books/categories")
def categories_get():
    unique_categories = set()
    for book in books:
        unique_categories.add(book["category"])
    
    return {"categories": list(unique_categories)}

@app.get("/books/latest")
def get_lastest():
    if not books:
        return {"message": "No books available"}
    #key, theo em hiểu thì đây là hàm để chỉ cho python so sánh cái gì. Ở đây là so sánh data["year"]
    #lambda đây là hàm ẩn danh ngắn gọn dùng để lấy ra "year"
    #vậy thì làm sao nó biết để trả về book? Theo em tìm hiểu thì đó là do hàm max của python đã làm việc đó, đây là thiết kế thông minh của python
    result = max(books, key=lambda b: b["year"])
    return result