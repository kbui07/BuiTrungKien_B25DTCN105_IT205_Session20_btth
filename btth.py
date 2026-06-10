import logging

logging.basicConfig(
    filename="arena_tickets.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

ticket_db = [
    {
        "ticket_id": "T01",
        "buyer_name": "Nguyen Van A",
        "price": 500.0,
        "status": "Booked",
        "seat": ("A", 1)
    },
    {
        "ticket_id": "T02",
        "buyer_name": "Tran Thi B",
        "price": 300.0,
        "status": "Cancelled",
        "seat": ("B", 5)
    },
    {
        "ticket_id": "T03",
        "buyer_name": "Le Van C",
        "price": 500.0,
        "status": "Booked",
        "seat": ("A", 2)
    }
]

def display_tickets(tickets):
    if not tickets:
        print("Không có vé nào trong danh sách.")
        return
    print("\n===== DANH SÁCH VÉ =====")
    for ticket in tickets:
        try:
            seat = f"{ticket['seat'][0]}-{ticket['seat'][1]}"
            status = ticket["status"]
            if status == "Cancelled":
                status += " [ĐÃ HỦY]"
            print(
                f"Mã vé: {ticket['ticket_id']} | "
                f"Khách hàng: {ticket['buyer_name']} | "
                f"Giá vé: {ticket['price']} | "
                f"Chỗ ngồi: {seat} | "
                f"Trạng thái: {status}"
            )
        except KeyError as e:
            print("Lỗi: Vé đang bị thiếu dữ liệu.")
            logging.error(f"Missing key: {e}")
    logging.info("User viewed ticket list")


def book_ticket(tickets):
    ticket_id = input("Nhập mã vé mới: ")
    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            print("Lỗi: Mã vé đã tồn tại.")
            logging.warning(f"Duplicate ticket ID: {ticket_id}")
            return
    buyer_name = input("Nhập tên khách hàng: ")
    while True:
        try:
            price = float(input("Nhập giá vé: "))
            if price > 0:
                break
            print("Giá vé phải lớn hơn 0.")
        except ValueError:
            print("Giá vé phải là số.")
            logging.warning("Invalid price input")
    area = input("Nhập khu vực ghế: ").upper()
    while True:
        try:
            seat_number = int(input("Nhập số ghế: "))
            break
        except ValueError:
            print("Số ghế phải là số nguyên.")
    tickets.append({
        "ticket_id": ticket_id,
        "buyer_name": buyer_name,
        "price": price,
        "status": "Booked",
        "seat": (area, seat_number)
    })
    print("Đặt vé thành công!")
    logging.info(f"Booked new ticket {ticket_id}")


def change_seat(tickets):
    ticket_id = input("Nhập mã vé cần đổi chỗ: ")
    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            area = input("Nhập khu vực mới: ").upper()
            while True:
                try:
                    seat_number = int(input("Nhập số ghế mới: "))
                    break
                except ValueError:
                    print("Số ghế phải là số nguyên.")
            ticket["seat"] = (area, seat_number)
            print(
                f"Đã đổi ghế vé {ticket_id} sang "
                f"{area}-{seat_number}"
            )
            logging.info(
                f"Seat changed for ticket {ticket_id} "
                f"to {area}-{seat_number}"
            )
            return
    print("Không tìm thấy vé.")
    logging.warning(f"Ticket {ticket_id} not found")


def cancel_ticket(tickets):
    ticket_id = input("Nhập mã vé cần hủy: ")
    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            if ticket["status"] == "Cancelled":
                print("Vé đã được hủy trước đó.")
            else:
                ticket["status"] = "Cancelled"
                print("Hủy vé thành công.")
                logging.warning(
                    f"Ticket {ticket_id} has been cancelled"
                )
            return
    print("Không tìm thấy vé.")
    logging.warning(f"Cancel failed - Ticket {ticket_id} not found")

def calculate_total_revenue(tickets):
    total = 0
    for ticket in tickets:
        if ticket["status"] == "Booked":
            total += ticket["price"]
    return total


def calculate_revenue(tickets):
    print("\n===== BÁO CÁO DOANH THU =====")
    try:
        booked = 0
        cancelled = 0
        for ticket in tickets:
            if ticket["status"] == "Booked":
                booked += 1
            elif ticket["status"] == "Cancelled":
                cancelled += 1
        total = calculate_total_revenue(tickets)
        print(f"Tổng vé đã đặt: {booked}")
        print(f"Tổng vé đã hủy: {cancelled}")
        print(f"Tổng doanh thu: {total}")

        logging.info(f"Revenue report generated. Total revenue: {total}")
    except KeyError as e:
        print("Lỗi dữ liệu vé.")
        logging.error(f"Missing key while calculating revenue: {e}")

if __name__ == "__main__":
    while True:
        choice = input("""
===== HỆ THỐNG QUẢN LÝ VÉ RIKKEI ESPORTS =====
1. Xem danh sách vé
2. Đặt vé mới
3. Đổi chỗ ngồi
4. Hủy vé
5. Báo cáo doanh thu
6. Thoát
Nhập lựa chọn (1-6):
""")

        match choice:
            case "1":
                display_tickets(ticket_db)

            case "2":
                book_ticket(ticket_db)

            case "3":
                change_seat(ticket_db)

            case "4":
                cancel_ticket(ticket_db)

            case "5":
                calculate_revenue(ticket_db)

            case "6":
                print("Thoát chương trình.")
                break

            case _:
                print("Lựa chọn không hợp lệ.")