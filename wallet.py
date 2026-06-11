import logging
import os

logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class InvalidAmountError(Exception):
    def __init__(self, amount):
        self.amount = amount
        super().__init__(
            f"Số tiền {amount} VND không hợp lệ"
        )

class InsufficientBalanceError(Exception):
    def __init__(self, amount, balance):
        self.amount = amount
        self.balance = balance

        super().__init__(
            f"Số dư không đủ. "
            f"Yêu cầu {amount} VND, "
            f"hiện có {balance} VND"
        )

class Wallet:

    def __init__(self):
        self.balance = 0

    def deposit(self, amount):
        if amount <= 0:
            raise InvalidAmountError(amount)

        self.balance += amount

        logging.info(
            "Deposit successful: +%s VND. Current Balance: %s",
            amount,
            self.balance
        )

    def transfer(self, phone, amount):
        if amount <= 0:
            raise InvalidAmountError(amount)

        if amount > self.balance:
            raise InsufficientBalanceError(amount,self.balance)

        if amount >= 10_000_000:
            logging.warning(
                "High value transaction detected: %s VND to %s",
                amount,
                phone
            )

        self.balance -= amount

        logging.info(
            "Transfer successful: -%s VND to %s. Current Balance: %s",
            amount,
            phone,
            self.balance
        )


def read_logs():
    print("\n--- 5 SỰ KIỆN GẦN NHẤT ---")

    if not os.path.exists("momo_transactions.log"):
        print("Chưa có lịch sử giao dịch nào trong hệ thống.")
        return

    with open(
        "momo_transactions.log",
        "r",
        encoding="utf-8"
    ) as file:
        logs = file.readlines()

    if not logs:
        print("Chưa có lịch sử giao dịch nào trong hệ thống.")
        return

    for index, log in enumerate(logs[-5:], start=1):
        print(f"{index}. {log.strip()}")


def main():
    wallet = Wallet()

    while True:
        choice = input("""
========== VÍ MOMO GIẢ LẬP ==========
1. Nạp tiền vào ví
2. Chuyển tiền
3. Xem lịch sử hệ thống
4. Xem số dư tài khoản
5. Thoát chương trình
====================================
Chọn chức năng (1-5): """)

        if choice == "1":
            print("\n--- NẠP TIỀN VÀO VÍ ---")

            while True:
                try:
                    amount = int(
                        input("Nhập số tiền cần nạp: ")
                    )

                    wallet.deposit(amount)

                    print(
                        f"\nNạp tiền thành công: "
                        f"+{amount:,} VND"
                    )

                    print(
                        f"Số dư hiện tại: "
                        f"{wallet.balance:,} VND"
                    )
                    break

                except ValueError:
                    logging.error(
                        "ValueError: Invalid numeric input "
                        "for deposit."
                    )
                    print(
                        "Lỗi: Vui lòng nhập số tiền hợp lệ."
                    )

                except InvalidAmountError as error:
                    logging.error(
                        "InvalidAmountError: Attempted "
                        "to process %s VND.",
                        error.amount
                    )
                    print(
                        "Lỗi: Số tiền giao dịch "
                        "phải lớn hơn 0."
                    )

        elif choice == "2":
            print("\n--- CHUYỂN TIỀN ---")

            phone = input(
                "Nhập số điện thoại người nhận: "
            )

            if not (
                phone.isdigit()
                and len(phone) == 10
            ):
                print("Số điện thoại không hợp lệ.")
                continue

            while True:
                try:
                    amount = int(
                        input("Nhập số tiền cần chuyển: ")
                    )

                    wallet.transfer(phone, amount)

                    print(
                        f"\nChuyển tiền thành công tới "
                        f"{phone}"
                    )

                    print(
                        f"Số tiền đã chuyển: "
                        f"{amount:,} VND"
                    )

                    print(
                        f"Số dư còn lại: "
                        f"{wallet.balance:,} VND"
                    )
                    break

                except ValueError:
                    logging.error(
                        "ValueError: Invalid numeric input "
                        "for transfer."
                    )
                    print(
                        "Lỗi: Vui lòng nhập số tiền hợp lệ."
                    )

                except InvalidAmountError as error:
                    logging.error(
                        "InvalidAmountError: Attempted "
                        "to process %s VND.",
                        error.amount
                    )

                    print(
                        "Lỗi: Số tiền giao dịch "
                        "phải lớn hơn 0."
                    )

                except InsufficientBalanceError as error:
                    logging.error(
                        "InsufficientBalanceError: "
                        "Attempted to transfer %s VND "
                        "with balance %s VND.",
                        error.amount,
                        error.balance
                    )

                    print(
                        "\nGiao dịch thất bại: "
                        "Số dư của bạn không đủ."
                    )

                    print(
                        f"Số dư hiện tại: "
                        f"{wallet.balance:,} VND"
                    )
                    break

        elif choice == "3":
            read_logs()

        elif choice == "4":
            logging.info(
                "Balance checked. Current Balance: %s",
                wallet.balance
            )

            print("\n--- SỐ DƯ VÍ MOMO ---")

            print(
                f"Số dư hiện tại: "
                f"{wallet.balance:,} VND"
            )

        elif choice == "5":
            logging.info("System shutdown")

            print(
                "\nCảm ơn bạn đã sử dụng dịch vụ."
            )
            break

        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()