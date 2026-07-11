class Student:
    def __init__(self, id, name, theory_score, practice_score, assignment_score):
        self.id = id
        self.name = name
        self.theory_score = theory_score
        self.practice_score = practice_score
        self.assignment_score = assignment_score
        self.average_score = 0
        self.academic_type = ""

        self.calculate_average()
        self.classify_academic()
    
    def calculate_average(self):
        self.average_score = (self.theory_score * 0.4) + (self.practice_score * 0.4) + (self.assignment_score * 0.2)
    def classify_academic(self):
        if self.average_score < 5:
            self.academic_type = "Yếu"
        elif self.average_score < 6.5:
            self.academic_type = "Trung bình"
        elif self.average_score < 8.0:
            self.academic_type = "Khá"
        else:
            self.academic_type = "Giỏi"


class  StudentManager:
    def __init__(self):
        self.students = []
    
    def add_student(self):
        print("---THÊM MỚI SINH VIÊN---")
        id  = input("Nhập mã sinh viên: ")
        name  = input("Nhập tên sinh viên: ")
        theory_score  = float(input("Nhập điểm lý thuyết: "))
        practice_score  = float(input("Nhập điểm thực hành: "))
        assignment_score = float(input("Nhập điểm  bài tập: "))

        new_std = Student(id, name, theory_score, practice_score, assignment_score)
        self.students.append(new_std)
        print("Thêm sinh viên thành công!")
    
    def show_all(self):
        if len(self.students) == 0:
            print("Danh sách sinh viên đang rỗng!")
            return
        print(f"{'Mã sinh viên':<15} | {'Họ tên':<25} | {'Điểm lý thuyết':<10} | {'Điểm thực hành':<15} | {'Điểm bài tập':<10} | {'Điểm tổng kết':<10} | {'Học lực'}")
        for std in self.students:
            print(f"{std.id:<15} | {std.name:<25} | {std.theory_score:<10} | {std.practice_score:<15} | {std.assignment_score:<10} | {std.average_score:<10} | {std.academic_type}")
    
    def update_student(self):
        print("---CẬP NHẬT SINH VIÊN---")
        std_id = input("Nhập mã sinh viên cần cập nhật: ")
        for std in self.students:
            if std.id == std_id:
                std.theory_score  = float(input("Nhập điểm lý thuyết: "))
                std.practice_score  = float(input("Nhập điểm thực hành: "))
                std.assignment_score = float(input("Nhập điểm  bài tập: "))

                std.calculate_average()
                std.classify_academic()
                print("Cập nhật điểm sinh viên thành công!")
                return
        print("Không tìm thấy sinh viên cần cập nhật!")
    
    
    def delete_student(self):
        delete_std = input("Nhập mã sinh viên cần xóa: ")
        for std in self.students:
            if std.id == delete_std:
                cofirm = input("Bạn có chắc muốn xóa sinh viên này không? (Y/N):")
                if cofirm.upper() == "Y":
                    self.students.remove(std)
                    print("Xóa sinh viên thành công!")
                else:
                    print("Đã hủy thao tác xóa!")
                return
        print("Không tìm thấy sinh viên cần xóa!")

    def search_student(self):
        keyword = input("Nhập tên sinh viên cần tìm kiếm: ")
        found = False
        for std in self.students:
            if keyword in std.name.lower():
                print(f"Mã: {std.id} | Tên: {std.name} | Điểm lý thuyết: {std.theory_score} | Điểm thực hành: {std.practice_score} | Điểm bài tập: {std.assignment_score} | Điểm tổng kết: {std.average_score} | Học lực: {std.academic_type}")
                found = True
        if not found:
            print("Không tìm thấy sinh viên phù hợp!")


            

manager = StudentManager() 


while True:
    choice = input("""
================ MENU ================
1. Hiển thị danh sách sinh viên
2. Thêm sinh viên mới
3. Cập nhật điểm sinh viên
4. Xóa sinh viên
5. Tìm kiếm sinh viên
6. Thoát
=====================================
Nhập lựa chọn của bạn:
""")
    match choice:
        case "1":
            manager.show_all()
        case "2":
            manager.add_student()
        case "3":
            manager.update_student()
        case "4":
            manager.delete_student()
        case "5":
            manager.search_student()
        case "6":
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý sinh viên!")
            break
        case _:
            print("Lựa chon không hợp lệ")

            