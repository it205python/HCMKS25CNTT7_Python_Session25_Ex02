class NetflixAccount:
    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email):
        self.email = email
        self.__password = ""
        self.__plan = "Basic"
        self.profiles = []

    @property
    def password(self):
        return "********"

    @password.setter
    def password(self, new_password):
        if (len(new_password) < 6):
            raise ValueError("Password is too short")

        self.__password = new_password

    @property
    def plan(self):
        return self.__plan

    @staticmethod
    def validate_email(email):
        if ("@" not in email or "." not in email):
            return False
        return True
    
    @classmethod
    def update_max_profiles(cls, new_limit):
        cls.max_profiles = new_limit

    def add_profile(self, profile_name):
        if (len(self.profiles) >= NetflixAccount.max_profiles):
            print("Đã đạt giới hạn số lượng Profile trên tài khoản này")
            return
        
        self.profiles.append(profile_name)
        print("Thêm thành công")

    def upgrade_plan(self, new_plan):
        valid_plans = ["Basic", "Standard", "Premium"]

        if (new_plan in valid_plans):
            self.__plan = new_plan
            print("Nâng cấp gói thành công")
        else:
            print("Gói không hợp lê")
    
    def display_info(self):
        print("===== THÔNG TIN TÀI KHOẢN =====")
        print("Email:", self.email)
        print("Password:", self.password)
        print("Plan:", self.plan)
        print("Profiles:", self.profiles)


def menu():
    print("""===== NETFLIX ACCOUNT MANAGER =====
1. Đăng ký tài khoản mới
2. Xem thông tin tài khoản
3. Thêm người xem
4. Nâng cấp gói cước
5. Cập nhật chính sách Netflix
6. Thoát chương trình
===================================""")


def main():
    current_account = None

    while True:
        menu()
        user_choice = input("Chọn chức năng (1-6): ")
        
        match user_choice:
            case "1":
                print("--- Đăng ký tài khoản mới ---")

                email = input("Nhập email: ")
                if (not NetflixAccount.validate_email(email)):
                    print("Email không hợp lệ, vui lòng chứa ký tự '@' và '.'")
                else:
                    account = NetflixAccount(email)
                    while True:
                        try:
                            password = input("Nhập mật khẩu: ")
                            account.password = password
                            break
                        except ValueError as e:
                            print(e)

                    current_account = account
                    print("Đăng ký tài khoản thành công.")
            case "2":
                print("--- Xem thông tin tài khoản ---")

                if (current_account is None):
                    print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
                else:
                    current_account.display_info()
            case "3":
                print("--- Thêm người xem ---")

                if (current_account is None):
                    print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
                else:
                    profile_name = input("Nhập tên profile: ")
                    current_account.add_profile(profile_name)
            case "4":
                print("--- Nâng cấp gói cước ---")

                if (current_account is None):
                    print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
                else:
                    new_plan = input("""1. Basic
2. Standard
3. Premium
Nhập tên gói:""")
                    current_account.upgrade_plan(new_plan)
            case "5":
                print("--- Cập nhật chính sách Netflix ---")

                new_limit = int(input("Nhập số lượng Profile tối đa mới: "))

                NetflixAccount.update_max_profiles(new_limit)

                print(f"Đã cập nhật giới hạn Profile toàn hệ thống thành {NetflixAccount.max_profiles}")
            case "6":
                print("Thoát chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng chọn (1-6)")

if (__name__ == "__main__"):
    main()

"""
(1) Phân tích giải pháp
Thiết kế Class: Nêu rõ cách bạn sử dụng Name Mangling (__) để giấu password và plan.
khi đặt tiền tố __ python sẽ tự động đổi tên nội bộ, từ đó giúp ngăn chặn việc truy cập hoặc chỉnh sửa từ bên ngoài

Phân biệt Method: Giải thích ngắn gọn cách Class Method ảnh hưởng đến tất cả các Instance hiện có.
Class Attribute max_profiles ảnh hưởng tất cả, giúp thay đổi chỉ bằng 1 lần cập nhật
"""