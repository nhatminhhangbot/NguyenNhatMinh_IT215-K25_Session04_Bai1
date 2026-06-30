"""
1. Khi gọi GET /products/1 => FastAPI hiểu đây là một chuỗi cố định, không phải tham số động => không tìm thấy route nào khớp => lỗi 404 Not Found
2. Dòng code khai báo sai Path Parameter: @app.get("/products/product_id")
3. /products/product_id không phải là Path Parameter vì không bọc product_id trong dấu ngoặc nhọn
4. Endpoint đúng: @app.get("/products/{product_id}")
"""

from fastapi import FastAPI
app = FastAPI()

products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
]


@app.get("/products/{product_id}")
async def get_product_detail(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product
    return {
        "message": "Không tìm thấy sản phẩm"
    }
