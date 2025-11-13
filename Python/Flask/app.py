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
# --- THÊM ROUTE MỚI: (DELETE) ---
@app.route("/delete/<task_name>", methods=["POST"])
def delete_task(task_name):
    # 1. Tải danh sách cũ
    tasks = load_tasks()
    
    # 2. Xóa task (nếu nó tồn tại)
    if task_name in tasks:
        tasks.remove(task_name)
    
    # 3. Lưu lại danh sách mới vào file JSON
    save_tasks(tasks)
    
    # 4. Lái người dùng quay về trang chủ
    return redirect(url_for("hello_world"))
# --- THÊM ROUTE MỚI: (UPDATE) ---
@app.route("/edit/<old_task_name>", methods=["GET", "POST"])
def edit_task(old_task_name):
    
    if request.method == "POST":
        # --- PHẦN 1: XỬ LÝ KHI NGƯỜI DÙNG NHẤN "LƯU" ---
        
        # 1. Lấy tên mới từ form
        new_task_name = request.form["new_task_name"]
        
        # 2. Tải danh sách
        tasks = load_tasks()
        
        # 3. Tìm vị trí (index) của task cũ
        try:
            # Dùng .index() để tìm xem task cũ nằm ở vị trí nào
            index_to_update = tasks.index(old_task_name)
            
            # 4. Cập nhật list tại vị trí đó
            tasks[index_to_update] = new_task_name
            
            # 5. Lưu lại file
            save_tasks(tasks)
        except ValueError:
            pass # (Nếu vì lý do gì đó không tìm thấy task, bỏ qua)
            
        # 6. Quay về trang chủ
        return redirect(url_for("hello_world"))

    else:
        # --- PHẦN 2: XỬ LÝ KHI NGƯỜI DÙNG BẤM "SỬA" ---
        # Chỉ đơn giản là hiển thị trang edit.html
        # và truyền tên task cũ vào
        return render_template("edit.html", task_cu=old_task_name)
# --- Chạy máy chủ ---
if __name__ == "__main__":
    app.run(debug=True)