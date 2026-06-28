from fastapi import FastAPI
import uvicorn

app = FastAPI()

# Dữ liệu giả lập bao gồm các dữ liệu chuẩn và các bẫy dữ liệu
books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20},
    {"id": 6, "title": "Java Basic"},                    # Bẫy 1: Thiếu trường quantity
    {"id": 7, "title": "Spring Boot", "quantity": -2}    # Bẫy 2: quantity âm
]

@app.get("/books/low-stock")
def get_low_stock_books():
    low_stock_books = []
    
    for book in books:
        # 1. Kiểm tra bẫy: Thiếu trường quantity
        if "quantity" not in book:
            continue
            
        qty = book["quantity"]
        
        # 2. Kiểm tra bẫy: Dữ liệu âm không hợp lệ
        if qty < 0:
            continue
            
        # 3. Kiểm tra điều kiện nghiệp vụ: <= 5
        if qty <= 5:
            low_stock_books.append(book)
            
    # Kiểm tra nếu mảng rỗng (không có sách nào sắp hết hàng)
    if not low_stock_books:
        return {
            "message": "Không có sách nào sắp hết hàng",
            "data": []
        }
        
    # Trả về dữ liệu nếu có sách sắp hết hàng
    return {
        "message": "Danh sách sách sắp hết hàng",
        "data": low_stock_books
    }

# if __name__ == "__main__":
#     uvicorn.run(app, host="127.0.0.1", port=8000)