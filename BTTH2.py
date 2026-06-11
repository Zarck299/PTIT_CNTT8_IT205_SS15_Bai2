#Phân tích
# Nếu dữ liệu được người dùng nhập vào và thay đổi theo từng lần gọi hàm → truyền qua Arguments.
# Nếu dữ liệu là trạng thái chung của toàn hệ thống và cần được cập nhật/lưu lại → thao tác trực tiếp với Global Variables
#Phần code:
atm_vault_balance = 50000000
user_account_balance = 10000000
def display_balances():
    """
    Hiển thị số dư tài khoản của người dùng và số tiền còn lại trong ATM.

    Returns:
        None
    """
    print("--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {user_account_balance:,} VND")
    print(f"(Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND")
def deposit_money(amount):
    """
    Nạp tiền vào tài khoản.

    Args:
        amount (int): Số tiền muốn nạp.

    Returns:
        bool: True nếu nạp thành công.
    """
    global user_account_balance
    global atm_vault_balance

    user_account_balance += amount
    atm_vault_balance += amount

    return True
def check_withdrawal_rules(amount):
    """
    Kiểm tra các điều kiện rút tiền.

    Args:
        amount (int): Số tiền cần rút.

    Returns:
        tuple:
            ("INVALID_AMOUNT", None)
            ("INSUFFICIENT_FUNDS", None)
            ("ATM_OUT_OF_CASH", None)
            ("OK", total_deduction)
    """
    fee = 1100
    total_deduction = amount + fee

    if amount % 50000 != 0:
        return "INVALID_AMOUNT", None

    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS", None

    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH", None

    return "OK", total_deduction
def execute_withdrawal(total_deduction, amount_to_dispense):
    """
    Thực hiện giao dịch rút tiền.

    Args:
        total_deduction (int): Tổng số tiền bị trừ.
        amount_to_dispense (int): Số tiền ATM trả cho khách.

    Returns:
        None
    """
    global user_account_balance
    global atm_vault_balance

    atm_vault_balance -= amount_to_dispense
    user_account_balance -= total_deduction

    print("Giao dịch đang xử lý...")
    print("Phí giao dịch: 1,100 VND")
    print(
        f"Bạn đã rút thành công "
        f"{amount_to_dispense:,} VND."
    )
    print(
        f"Số dư tài khoản còn lại: "
        f"{user_account_balance:,} VND."
    )
def main():
    while True:
        print("\n============= SMART ATM =============")
        print("1. Xem số dư")
        print("2. Nạp tiền")
        print("3. Rút tiền")
        print("4. Kết thúc giao dịch")
        print("=====================================")
        try:
            choice = int(input("Vui lòng chọn giao dịch (1-4): "))
        except ValueError:
            print("Vui lòng nhập đúng kiểu dữ liệu số.")
            continue
        if choice == 1:
            display_balances()
        elif choice == 2:
            print("--- NẠP TIỀN ---")
            try:
                amount = int(input("Nhập số tiền muốn nạp: "))
            except ValueError:
                print("Vui lòng nhập đúng kiểu dữ liệu số.")
                continue
            if amount <= 0:
                print("Số tiền không hợp lệ.")
                continue
            if deposit_money(amount):
                print(
                    f"Giao dịch thành công! "
                    f"Số dư tài khoản hiện tại: "
                    f"{user_account_balance:,} VND."
                )
        elif choice == 3:
            print("--- RÚT TIỀN ---")

            try:
                amount = int(input("Nhập số tiền cần rút: "))
            except ValueError:
                print("Vui lòng nhập đúng kiểu dữ liệu số.")
                continue
            if amount <= 0:
                print("Số tiền không hợp lệ.")
                continue
            status, total_deduction = \
                check_withdrawal_rules(amount)
            if status == "INVALID_AMOUNT":
                print("Số tiền rút phải là bội số của 50,000")
            elif status == "INSUFFICIENT_FUNDS":
                print(
                    "Giao dịch thất bại: "
                    "Số dư tài khoản không đủ."
                )
            elif status == "ATM_OUT_OF_CASH":
                print(
                    "Giao dịch thất bại: "
                    "Máy ATM không đủ tiền mặt để phục vụ."
                )
            else:
                execute_withdrawal(
                    total_deduction,
                    amount
                )
        elif choice == 4:
            print("Cảm ơn quý khách đã sử dụng dịch vụ!")
            break
        else:
            print("Lựa chọn không hợp lệ.")
main()