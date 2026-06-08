students = [
    {"id": "SV001", "name": "Nguyen Van A", "math_score": 8.5, "physics_score": 7.0, "chemistry_score": 9.0},
    {"id": "SV002", "name": "Tran Thi B", "math_score": 7.8, "physics_score": 8.2, "chemistry_score": 7.5},
    {"id": "SV003", "name": "Le Van C", "math_score": 9.2, "physics_score": 8.8, "chemistry_score": 9.5}
]


def display_students(student_list):
    print("\n--------------------------------------- DANH SÁCH SINH VIÊN ----------------------------------------")
    print(f"{'ID':<7} | {'Tên':<20} | {'Toán':<10} | {'Lý':<10} | {'Hóa':<10} | {'TB':<10} | {'Xếp loại'}")
    print("-" * 100)

    for student in student_list:
        avg_score = (student['math_score'] + student['physics_score'] + student['chemistry_score']) / 3
        if avg_score >= 8:
            grade = "Giỏi"
        elif avg_score >= 7:
            grade = "Khá"
        elif avg_score >= 5:
            grade = "Trung bình"
        else:
            grade = "Yếu"

        print(f"{student['id']:<7} | {student['name']:<20} | {student['math_score']:<10} | {student['physics_score']:<10} | {student['chemistry_score']:<10} | {avg_score:<10.2f} | {grade}")

    print("-" * 100)


def add_student(student_list):
    print("\n --------- THÊM SINH VIÊN MỚI ---------")
    new_id = input("Nhập mã sinh viên: ").strip().upper()
    for student in student_list:
        if student['id'] == new_id:
            print(f"Mã sinh viên {new_id} đã tồn tại! Vui lòng nhập mã khác.")
            return
    new_name = input("Nhập tên sinh viên: ").strip().title()
    new_math_score = float(input("Nhập điểm Toán: "))
    new_physics_score = float(input("Nhập điểm Lý: "))
    new_chemistry_score = float(input("Nhập điểm Hóa: "))

    if new_math_score < 0 or new_math_score > 10 or new_physics_score < 0 or new_physics_score > 10 or new_chemistry_score < 0 or new_chemistry_score > 10:
        print("Điểm số phải nằm trong khoảng từ 0 đến 10! Vui lòng nhập lại.")
        return

    new_student = {
        "id": new_id,
        "name": new_name,
        "math_score": new_math_score,
        "physics_score": new_physics_score,
        "chemistry_score": new_chemistry_score
    }
    student_list.append(new_student)
    print(f"Sinh viên {new_name} đã được thêm vào danh sách.")


def update_student_score(student_list):
    print("\n --------- CẬP NHẬT ĐIỂM SINH VIÊN ---------")

    student_id = input("Nhập mã sinh viên cần cập nhật: ").strip().upper()
    found_student = None
    for student in student_list:
        if student['id'] == student_id:
            found_student = student
            break

    if found_student is None:
        print(f"Không tìm thấy sinh viên có mã {student_id}!")
        return

    new_math_score = float(input("Nhập điểm Toán mới: "))
    new_physics_score = float(input("Nhập điểm Lý mới: "))
    new_chemistry_score = float(input("Nhập điểm Hóa mới: "))

    found_student['math_score'] = new_math_score
    found_student['physics_score'] = new_physics_score
    found_student['chemistry_score'] = new_chemistry_score
    print(f"Điểm của sinh viên {found_student['name']} đã được cập nhật.")

def delete_student(student_list):
    print("\n --- XÓA SINH VIÊN ---")
    
    student_id = input("Nhập mã sinh viên cần xóa: ").strip().upper()
    found_student = None
    for student in student_list:
        if student['id'] == student_id:
            found_student = student
            break

    if found_student is None:
        print(f"Không tìm thấy sinh viên có mã {student_id}!")
        return

    student_list.remove(found_student)
    print(f"Sinh viên {found_student['name']} đã được xóa khỏi danh sách.")

def search_student(student_list):
    print("\n --- TÌM KIẾM SINH VIÊN ---")
    search_choice = input("Tìm kiếm theo (1) Mã sinh viên hoặc (2) Tên sinh viên? Nhập 1 hoặc 2: ").strip()
    if search_choice == "1":
        student_id = input("Nhập mã sinh viên cần tìm: ").strip().upper()

        for student in student_list:
            if student['id'] == student_id:
                print(f"Đã tìm thấy sinh viên: {student['name']} (ID: {student['id']})")
                return
        print(f"Không tìm thấy sinh viên có mã {student_id}!")

    elif search_choice == "2":
        name_query = input("Nhập tên sinh viên cần tìm: ").strip().lower()
        found_students = [student for student in student_list if name_query in student['name'].lower()]

        if found_students:
            print(f"Đã tìm thấy {len(found_students)} sinh viên có tên chứa '{name_query}':")
            for student in found_students:
                print(f"- {student['name']} (ID: {student['id']})")
        else:
            print(f"Không tìm thấy sinh viên nào có tên chứa '{name_query}'!")
    else:
        print("Lựa chọn không hợp lệ! Vui lòng nhập 1 hoặc 2.")

 

def main():
    while True:
        print("\n-------- QUẢN LÝ SINH VIÊN ---------")
        print("1. Hiển thị danh sách sinh viên")
        print("2. Thêm sinh viên mới")
        print("3. Cập nhật kết quả học tập")
        print("4. Xoá sinh viên")
        print("5. Tìm kiếm sinh viên")
        print("6. Thống kê điểm TB")
        print("7. Phân loại học lực")
        print("8. Thoát")

        choice = input("Lựa chọn từ 1 - 8: ")

        match choice:
            case "1":  
                display_students(students)
            case "2":  
                add_student(students)
            case "3":  
                update_student_score(students)
            case "4":  
                delete_student(students)
            case "5":  
                search_student(students)
            # case "6": 
            # case "7":  
            case "8":  
                print("Thoát chương trình. Hẹn gặp lại!")
                break
            case _:
                print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 8.")  
        
main()