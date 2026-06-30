# PHÂN TÍCH LỖI
# câu 1: Endpoint hiện tại có Path Parameter là {status}
# câu 2: Path Parameter trong bài là status
# câu 3: Khi gọi /orders/status/pending thì status nhận giá trị "pending"
# câu 4: API trả về sai dữ liệu vì không dùng status để lọc đơn hàng
# câu 5: Dòng "return orders" trả về toàn bộ danh sách nên bỏ qua giá trị status

# SỬA CODE
from fastapi import FastAPI
app = FastAPI()

orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]

@app.get("/orders/status/{status}")
def get_orders_by_status(status: str):
    valid_status = ["pending", "paid", "cancelled"]
    if status not in valid_status:
        return {"message": "Trạng thái đơn hàng không hợp lệ"}
    result = []
    for order in orders:
        if order["status"] == status:
            result.append(order)
    return result