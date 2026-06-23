from abc import ABC, abstractmethod
import re

class BaseEmployee(ABC):
    company_name = "Rikkei Education"
    base_salary_rate = 3000000

    def __init__(self, emp_code, full_name):
        self.emp_code = emp_code
        self.full_name = full_name
        self.__working_hours = 0

    @property
    def working_hours(self):
        return self.__working_hours

    def _add_hours(self, hours):
        self.__working_hours += hours

    @abstractmethod
    def calculate_salary(self):
        pass

    @abstractmethod
    def update_kpi(self, progress):
        pass

    def __add__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours + other.working_hours

    def __lt__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours < other.working_hours

    @staticmethod
    def validate_employee_code(emp_code):
        return bool(re.fullmatch(r'RKE\d{7}', emp_code))

    @classmethod
    def update_base_salary_rate(cls, new_rate):
        cls.base_salary_rate = new_rate


class Lecturer(BaseEmployee):
    def __init__(self, emp_code, full_name):
        super().__init__(emp_code, full_name)
        self.teaching_slots = 0
        self.kpi_status = "0%"

    def calculate_salary(self):
        return (self.working_hours * self.base_salary_rate) + (self.teaching_slots * 500000)

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")
        self.kpi_status = f"{progress}%"

    def conduct_class(self):
        self.teaching_slots += 1
        self._add_hours(2)


class AdmissionStaff(BaseEmployee):
    def __init__(self, emp_code, full_name):
        super().__init__(emp_code, full_name)
        self.revenue_generated = 0
        self.kpi_target = 100000000

    def calculate_salary(self):
        return (self.working_hours * self.base_salary_rate) + (self.revenue_generated * 0.05)

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")
        self.revenue_generated += progress


class HybridManager(Lecturer, AdmissionStaff):
    def __init__(self, emp_code, full_name):
        super().__init__(emp_code, full_name)

    def calculate_salary(self):
        base = self.working_hours * self.base_salary_rate
        teaching_bonus = self.teaching_slots * 500000
        commission = self.revenue_generated * 0.05
        return base + teaching_bonus + commission

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")
        self.revenue_generated += progress


class VietcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print(f"[Hệ thống VCB Corporate]: Đang kết nối tới cổng chi trả Rikkei...")
        print(f"Xác thực đối tác bằng Duck Typing thành công!")
        print(f"Ngân hàng đối tác đã giải ngân thành công số tiền: {amount:,.0f} VND tới nhân sự {employee.emp_code}.")


class TechcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print(f"[Hệ thống TCB Corporate]: Đang kết nối tới cổng chi trả Rikkei...")
        print(f"Xác thực đối tác bằng Duck Typing thành công!")
        print(f"Ngân hàng đối tác đã giải ngân thành công số tiền: {amount:,.0f} VND tới nhân sự {employee.emp_code}.")


def execute_payroll(payment_service, employee, amount):
    try:
        payment_service.transfer_salary(employee, amount)
    except AttributeError:
        print("Cổng dịch vụ ngân hàng doanh nghiệp không hợp lệ hoặc chưa được liên kết liên thông kỹ thuật.")


def hire_employee():
    print("--- CHỌN LOẠI NHÂN SỰ KHỞI TẠO ---")
    print("1. Lecturer (Giảng viên chuyên trách)")
    print("2. Admission Staff (Nhân viên Tuyển sinh)")
    print("3. Hybrid Manager (Quản lý kiêm Giảng dạy)")
    choice = input("Chọn loại nhân sự (1-3): ").strip()
    match choice:
        case "1" | "2" | "3":
            pass
        case _:
            print("Lựa chọn không hợp lệ!")
            return None
    emp_code = input("Nhập mã nhân sự 10 ký tự: ").strip()
    if not BaseEmployee.validate_employee_code(emp_code):
        print("Mã nhân sự không hợp lệ! Phải gồm đúng 10 ký tự và bắt đầu bằng RKE.")
        return None
    full_name = " ".join(input("Nhập họ và tên: ").split()).upper()
    match choice:
        case "1":
            emp = Lecturer(emp_code, full_name)
            print("Tuyển dụng Giảng viên thành công!")
        case "2":
            emp = AdmissionStaff(emp_code, full_name)
            print("Tuyển dụng Nhân viên Tuyển sinh thành công!")
        case "3":
            emp = HybridManager(emp_code, full_name)
            print("Tuyển dụng Hybrid Manager thành công!")
    print(f"Tên nhân sự: {full_name}")
    return emp


def view_info(current_employee):
    if current_employee is None:
        print("Chưa có nhân sự nào được tạo!")
        return
    print("--- THÔNG TIN NHÂN SỰ HIỆN TẠI ---")
    print(f"Loại nhân sự: {type(current_employee).__name__}")
    print(f"Tổ chức: {current_employee.company_name}")
    print(f"Mã nhân sự: {current_employee.emp_code}")
    print(f"Họ và tên: {current_employee.full_name}")
    print(f"Số giờ làm việc: {current_employee.working_hours} giờ")
    if isinstance(current_employee, Lecturer):
        print(f"Số ca đã dạy: {current_employee.teaching_slots} ca")
    if isinstance(current_employee, AdmissionStaff):
        print(f"Doanh số mang về: {current_employee.revenue_generated:,.0f} VND")
    print("--- THỨ TỰ KẾ THỪA MRO ---")
    for cls in type(current_employee).__mro__:
        print(f"  {cls}")


def record_work(current_employee):
    if current_employee is None:
        print("Chưa có nhân sự nào được tạo!")
        return
    print("--- GHI NHẬN CÔNG NHẬT & HIỆU SUẤT ---")
    print("1. Ghi nhận tham gia đứng lớp (Chỉ dành cho Giảng viên/Hybrid)")
    print("2. Cập nhật tiến độ KPI / Doanh số")
    task = input("Chọn tác vụ (1-2): ").strip()
    match task:
        case "1":
            if not isinstance(current_employee, Lecturer):
                print("Chức năng này chỉ dành cho Giảng viên hoặc Hybrid Manager!")
                return
            current_employee.conduct_class()
            print("Ghi nhận thành công! Thầy/Cô đã hoàn thành thêm 1 ca dạy.")
            print(f"Số ca dạy hiện tại: {current_employee.teaching_slots} ca.")
            print(f"Số giờ làm việc tích lũy: +2 giờ.")
        case "2":
            try:
                value = float(input("Nhập giá trị doanh số hợp đồng mới mang về: ").strip())
                current_employee.update_kpi(value)
                print("Cập nhật KPI thành công!")
                if isinstance(current_employee, AdmissionStaff):
                    print(f"Doanh số tích lũy mới: {current_employee.revenue_generated:,.0f} VND.")
            except ValueError as e:
                print(e)
        case _:
            print("Lựa chọn không hợp lệ!")


def view_salary(current_employee):
    if current_employee is None:
        print("Chưa có nhân sự nào được tạo!")
        return
    salary = current_employee.calculate_salary()
    base_pay = current_employee.working_hours * current_employee.base_salary_rate
    bonus = salary - base_pay
    print("--- CHI TIẾT QUỸ LƯƠNG NHÂN SỰ ---")
    print(f"Nhân sự: {current_employee.full_name} (Loại: {type(current_employee).__name__})")
    print(f"Mức lương cơ sở hệ thống: {current_employee.base_salary_rate:,.0f} VND")
    print(f"Số giờ làm việc tích lũy: {current_employee.working_hours} giờ")
    print(f"Lương cứng tính theo giờ: {base_pay:,.0f} VND")
    print(f"Phụ cấp ca dạy + Hoa hồng tuyển sinh tích hợp: {bonus:,.0f} VND")
    print(f"Tổng lương thực nhận tháng này: {salary:,.0f} VND")


def compare_hours(current_employee, employees):
    if current_employee is None:
        print("Chưa có nhân sự nào được tạo!")
        return
    others = [e for e in employees if e.emp_code != current_employee.emp_code]
    if not others:
        print("Không có nhân sự nào khác trong hệ thống để so sánh!")
        return
    print("--- ĐỒNG BỘ & SO SÁNH GIỜ CÔNG (OPERATOR OVERLOADING) ---")
    print(f"Nhân sự hiện tại (A): {current_employee.full_name} (Giờ công: {current_employee.working_hours} giờ)")
    for i, e in enumerate(others):
        print(f"{i+1}. {e.emp_code} ({e.full_name} - Giờ công: {e.working_hours} giờ)")
    try:
        idx = int(input("Chọn số thứ tự nhân sự đối ứng (B): ").strip()) - 1
        if idx < 0 or idx >= len(others):
            print("Lựa chọn không hợp lệ!")
            return
        other = others[idx]
        result_lt = current_employee < other
        result_add = current_employee + other
        if result_lt is NotImplemented or result_add is NotImplemented:
            print("Không thể so sánh với đối tượng không hợp lệ.")
            return
        msg = "ÍT HƠN" if result_lt else "KHÔNG ÍT HƠN"
        print(f"[Kết quả So sánh (__lt__)]: Giờ công cống hiến của nhân sự A {msg} nhân sự B.")
        print(f"[Kết quả Tổng hợp (__add__)]: Tổng số giờ làm việc của cả 2 nhân sự là: {result_add} giờ.")
    except (ValueError, TypeError):
        print("Lựa chọn không hợp lệ!")


def payroll_gateway(current_employee):
    if current_employee is None:
        print("Chưa có nhân sự nào được tạo!")
        return
    print("--- CHI TRẢ LƯƠNG QUA CỔNG ĐỐI TÁC TRUNG GIAN ---")
    print("1. Chi trả qua tài khoản Doanh nghiệp Vietcombank")
    print("2. Chi trả qua tài khoản Doanh nghiệp Techcombank")
    choice = input("Chọn cổng ngân hàng (1-2): ").strip()
    try:
        amount = float(input("Nhập số tiền giải ngân: ").strip())
    except ValueError:
        print("Số tiền không hợp lệ!")
        return
    match choice:
        case "1":
            service = VietcombankCorporateService()
        case "2":
            service = TechcombankCorporateService()
        case _:
            print("Lựa chọn không hợp lệ!")
            return
    execute_payroll(service, current_employee, amount)


def main():
    employees = []
    current_employee = None
    while True:
        print("\n===== RIKKEI EDUCATION HR SIMULATOR PRO =====")
        print("1. Tuyển dụng nhân sự mới (Chọn loại hợp đồng nhân sự)")
        print("2. Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)")
        print("3. Ghi nhận công nhật & Cập nhật KPI (Tính đa hình)")
        print("4. Tổng hợp quỹ lương và ngân sách chi trả")
        print("5. Kiểm tra gộp giờ làm việc & So sánh hiệu suất (Overloading)")
        print("6. Giải ngân lương qua Cổng thanh toán đối tác (Duck Typing)")
        print("7. Thoát chương trình")
        print("==============================================")
        choice = input("Chọn chức năng (1-7): ").strip()
        match choice:
            case "1":
                emp = hire_employee()
                if emp:
                    employees.append(emp)
                    current_employee = emp
            case "2":
                view_info(current_employee)
            case "3":
                record_work(current_employee)
            case "4":
                view_salary(current_employee)
            case "5":
                compare_hours(current_employee, employees)
            case "6":
                payroll_gateway(current_employee)
            case "7":
                print("Cảm ơn đã sử dụng hệ thống Quản lý Nhân sự Rikkei Education Pro!")
                break
            case _:
                print("Chức năng không hợp lệ, vui lòng chọn từ 1-7.")

main()