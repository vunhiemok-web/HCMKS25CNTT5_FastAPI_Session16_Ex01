# PHÂN TÍCH VÀ THIẾT KẾ LIÊN KẾT NHIỀU - NHIỀU (N-N) TRONG SQLALCHEMY ORM
# Phần 1: Phân tích và đề xuất đa giải pháp cấu hình
# 6.1. Phân tích truy xuất quan hệ
# Câu 1. Khóa ngoại (ForeignKey) đóng vai trò gì trong việc thiết lập mối liên kết Nhiều - Nhiều? Chúng phải được đặt ở bảng nào trong 3 bảng trên? Tại sao?

# ForeignKey có vai trò tạo mối liên kết giữa các bảng trong cơ sở dữ liệu, giúp đảm bảo tính toàn vẹn tham chiếu. Trong quan hệ Nhiều - Nhiều (N-N), khóa ngoại được đặt ở bảng trung gian Enrollment.

# Cụ thể:

# student_id tham chiếu đến students.id
# course_id tham chiếu đến courses.id

# Lý do:

# Một sinh viên có thể đăng ký nhiều khóa học.
# Một khóa học có thể có nhiều sinh viên.
# Nếu đặt khóa ngoại trực tiếp trong bảng Student hoặc Course thì không thể biểu diễn đầy đủ quan hệ nhiều - nhiều.
# Bảng Enrollment sẽ lưu từng cặp (student_id, course_id), mỗi dòng đại diện cho một lần đăng ký học.

# Nhờ đó cơ sở dữ liệu luôn đảm bảo rằng một lượt đăng ký chỉ tồn tại khi sinh viên và khóa học đều tồn tại.

# Câu 2. Khi cấu hình relationship trong SQLAlchemy, tham số back_populates có bắt buộc phải giống với tên bảng trong cơ sở dữ liệu hay không? Hãy giải thích bản chất của tham số này.

# Không bắt buộc.

# back_populates không liên quan đến tên bảng trong cơ sở dữ liệu mà chỉ là tên của thuộc tính relationship ở Model phía đối diện.

# Ví dụ:

# class Student(Base):
#     course = relationship("Course", back_populates="student")

# class Course(Base):
#     student = relationship("Student", back_populates="course")

# Trong ví dụ trên:

# Student có thuộc tính course.
# Course có thuộc tính student.

# Hai tên này chỉ cần trỏ đúng vào nhau thông qua back_populates.

# Mục đích của back_populates là:

# Đồng bộ quan hệ hai chiều.
# Khi cập nhật một phía thì phía còn lại cũng được SQLAlchemy cập nhật.
# Giúp truy xuất dữ liệu từ cả hai phía dễ dàng.
# 6.2. Đề xuất hai giải pháp cấu hình Model
# Giải pháp 1: Sử dụng liên kết trực tiếp bằng secondary

# Ý tưởng:

# Tạo bảng trung gian Enrollment và truyền bảng này vào tham số secondary của relationship.

# Ví dụ:

# course = relationship(
#     "Course",
#     secondary=Enrollment,
#     back_populates="student"
# )

# và

# student = relationship(
#     "Student",
#     secondary=Enrollment,
#     back_populates="course"
# )

# Khi đó có thể truy xuất trực tiếp:

# course.students

# hoặc

# student.courses

# Ưu điểm:

# Code ngắn gọn.
# Truy xuất trực tiếp.
# Không cần duyệt bảng trung gian.

# Nhược điểm:

# Chỉ phù hợp khi bảng trung gian chỉ dùng để liên kết.
# Nếu bảng trung gian có thêm các thông tin như ngày đăng ký, điểm số... thì khó mở rộng.
# Giải pháp 2: Sử dụng hai quan hệ 1-N thông qua bảng Enrollment

# Ý tưởng:

# Không sử dụng secondary.

# Thay vào đó:

# Student

# ↓

# Enrollment

# ↓

# Course

# Cấu hình:

# Student có nhiều Enrollment.

# Course có nhiều Enrollment.

# Enrollment liên kết đến Student và Course.

# Muốn lấy danh sách sinh viên của một khóa học:

# students = []

# for enrollment in course.enrollments:
#     students.append(enrollment.student)

# Ưu điểm:

# Quản lý được nhiều thông tin trong bảng Enrollment.
# Dễ mở rộng nếu bảng trung gian có thêm thuộc tính.

# Nhược điểm:

# Code dài hơn.
# Phải duyệt qua bảng Enrollment mới lấy được Student.
# Phần 2: So sánh và lựa chọn cấu hình
# 6.3. Bảng so sánh
# Tiêu chí  |	Giải pháp 1 (secondary) |	Giải pháp 2 (hai quan hệ 1-N)
# Độ ngắn gọn của code  |	Rất ngắn gọn    |	Dài hơn
# Truy xuất sinh viên từ Course |	course.students |	Phải duyệt course.enrollments rồi lấy enrollment.student
# Độ dễ hiểu với người mới  |   	Dễ hiểu, ít code    |	Phức tạp hơn vì phải qua bảng trung gian
# Giải pháp nào giúp lập trình viên viết code ngắn gọn hơn?

# Giải pháp 1.

# Do SQLAlchemy tự xử lý việc nối bảng nên lập trình viên chỉ cần truy cập trực tiếp:

# course.students

# thay vì phải dùng vòng lặp.

# Trong thực tế học tập ở slide, giải pháp nào được khuyến khích sử dụng?

# Giải pháp sử dụng secondary được khuyến khích khi bảng trung gian chỉ dùng để liên kết hai bảng và không chứa thêm dữ liệu khác.

# Giải pháp này giúp mã nguồn ngắn gọn, dễ đọc và thuận tiện khi truy xuất dữ liệu.

# 6.4. Lựa chọn giải pháp

# Em lựa chọn Giải pháp 1 (sử dụng secondary) để xây dựng mô hình.

# Lý do:

# Code ngắn gọn.
# Dễ đọc và dễ bảo trì.
# Truy xuất dữ liệu nhanh chóng thông qua course.students hoặc student.courses.
# Phù hợp với yêu cầu của bài toán vì bảng Enrollment chỉ dùng để liên kết giữa Student và Course, không lưu thêm thông tin khác.
# Phần 3: Thiết kế và triển khai source code Model
# 6.5. Các bước thực hiện

# Bước 1: Khai báo lớp Base bằng declarative_base().

# Bước 2: Khai báo bảng trung gian Enrollment.

# Bước 3: Khai báo hai khóa ngoại student_id và course_id trong Enrollment.

# Bước 4: Thiết lập khóa chính cho bảng trung gian.

# Bước 5: Khai báo lớp Student.

# Bước 6: Khai báo các cột id, full_name và email.

# Bước 7: Khai báo relationship từ Student đến Course bằng secondary.

# Bước 8: Khai báo lớp Course.

# Bước 9: Khai báo các cột id và name.

# Bước 10: Khai báo relationship từ Course đến Student bằng secondary.

# Bước 11: Sử dụng back_populates để đồng bộ quan hệ hai chiều.

# Bước 12: Hoàn thành cấu trúc Model.

from sqlalchemy.orm import declarative_base, relationship
from sqlalchemy import Column, String, Integer, ForeignKey, Table

Base = declarative_base()

Enrollment = Table(
    "student_course",
    Base.metadata,
    Column("student_id", Integer, ForeignKey("students.id"), primary_key=True),
    Column("course_id", Integer, ForeignKey("courses.id"), primary_key=True)
)

class Student(Base):
    __tablename__ = "students"
    
    id = Column(Integer, primary_key=True)
    full_name = Column(String(50))
    email = Column(String(15))
    
    course = relationship("Course",secondary= Enrollment, back_populates="student")
    
class Course(Base):
    __tablename__ = "courses"
    
    id = Column(Integer, primary_key=True)
    name = Column(String(50))
    
    student = relationship("Student",secondary= Enrollment, back_populates="course")