#5.copy từ OPP
import json
FILE_NAME = "task.json"

# 1.2 Import thêm render_template 1.3 import thêm 3 thứ nữa: request, redirect, url_for
from flask import Flask , render_template, request, redirect, url_for # 1.1 Import "bộ công cụ" Flask
#6.copy save của OOP
def save_tasks(tasks_list):
    with open(FILE_NAME, "w") as f:
        json.dump(tasks_list, f)
#5.copy từ OPP(OOP/Final OOP/todo_level2_save_when_out.py)
def load_tasks():
    try: 
        with open(FILE_NAME, "r") as f:
            return json.load(f) #json.load(ở trang này, sang file khác) -> load từ file mới về bên đây
    except FileNotFoundError:
        return[]

# 2. Tạo một "ứng dụng" web
app = Flask(__name__)

# 3. Định nghĩa "con đường" (route)
# Đây là "phép thuật": Biến hàm Python thành trang web
@app.route("/")
def hello_world():
    # 4. Đây là thứ người dùng sẽ thấy
    #return "Hello, World! Trang web đầu tiên của tôi!" (này là phần giờ thì thực hành chuyển sang Html khác)
   # return render_template("index.html")
    tasks = load_tasks()
    return render_template("index.html", tasks_list = tasks)

@app.route("/hello/<name>")
def say_hello(name):
    #return "Welcome, " + name + "!" (này là phần giờ thì thực hành chuyển sang Html khác)
    return render_template("hello.html" , user_name=name)

@app.route("/add", methods=["POST"]) # Chỉ chấp nhận phương thức POST
def add_task():
    # 1. Lấy dữ liệu từ form
    # "task_name" phải khớp với thuộc tính 'name' trong HTML
    new_task = request.form["task_name"]
    
    # 2. Tải danh sách cũ
    tasks = load_tasks()
    
    # 3. Thêm task mới vào
    tasks.append(new_task)
    
    # 4. Lưu danh sách mới vào file JSON
    save_tasks(tasks)
    
    # 5. Lái người dùng quay về trang chủ
    return redirect(url_for("hello_world"))
# --- Chạy máy chủ ---
if __name__ == "__main__":
    app.run(debug=True)