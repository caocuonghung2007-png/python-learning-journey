import requests # 1. Import "cái điện thoại"
import json     # Chúng ta vẫn cần json để đọc dữ liệu

# 2. Đây là "số điện thoại" (URL) của API
# API này trả về một "to-do" ngẫu nhiên có ID là 1
url = "https://jsonplaceholder.typicode.com/todos/1"

# 3. Thực hiện cuộc gọi (gửi "yêu cầu")
# Chúng ta dùng "requests.get()" để YÊU CẦU lấy dữ liệu
print("Đang gọi đến máy chủ...")
response = requests.get(url)

# 4. Nhận "phản hồi"
print("Đã nhận được phản hồi!")
print(response) # Sẽ in ra <Response [200]> (200 nghĩa là THÀNH CÔNG!)

# 5. Đọc dữ liệu JSON
# response.json() là phép thuật biến đổi văn bản JSON thành Dictionary!
data = response.json()

# 6. Bây giờ 'data' là một Dictionary Python bình thường!
print("--- Dữ Liệu Đã Lấy Về ---")
print(data)
print("-----------------------")
print("Tiêu đề công việc là:", data["title"])
print("Công việc đã hoàn thành chưa?", data["completed"])