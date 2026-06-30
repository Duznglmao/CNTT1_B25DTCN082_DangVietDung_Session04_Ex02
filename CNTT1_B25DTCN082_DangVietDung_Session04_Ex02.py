"""
API đã có Path Parameter là {status} nhưng chưa sử dụng giá trị này để lọc dữ liệu.
Khi gọi /orders/status/pending thì biến status sẽ nhận giá trị "pending".
Do hàm đang return toàn bộ orders nên API trả về sai nghiệp vụ.
Kiểm tra status có hợp lệ trước khi lọc dữ liệu.
Nếu hợp lệ thì chỉ trả về các đơn hàng có trạng thái tương ứng.
"""

from fastapi import FastAPI

app = FastAPI()

orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"},
]


@app.get("/orders/status/{status}")
def get_orders_by_status(status: str):
    valid_status = {"pending", "paid", "cancelled"}

    if status not in valid_status:
        return {"message": "Trạng thái đơn hàng không hợp lệ"}

    return [order for order in orders if order["status"] == status]
