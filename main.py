import logging

logging.basicConfig(
    filename='arena_tickets.log',
    filemode='a',
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    level=logging.INFO
)

ticket_db = [
    {"ticket_id": "T01", "buyer_name": "Nguyen Van A", "price": 500.0, "status": "Booked", "seat": ("A", 1)},
    {"ticket_id": "T02", "buyer_name": "Tran Thi B", "price": 300.0, "status": "Cancelled", "seat": ("B", 5)},
    {"ticket_id": "T03", "buyer_name": "Le Van C", "price": 500.0, "status": "Booked", "seat": ("A", 2)}
]

def calculate_total_revenue(ticket_list):
    total = 0.0
    for ticket in ticket_list:
        if ticket["status"] == "Booked":
            total += ticket["price"]
    return total

def get_valid_price():
    while True:
        try:
            val = float(input("Nhập giá vé ").strip())
            if val <= 0:
                print("Giá vé phải lớn hơn 0 Vui lòng nhập lại")
                continue
            return val
        except ValueError:
            print("Giá vé phải là số Vui lòng nhập lại")
            logging.warning("Invalid price input while booking ticket")

def get_valid_seat_number():
    while True:
        try:
            val = int(input("Nhập số ghế ").strip())
            if val <= 0:
                print("Số ghế phải là số nguyên dương lớn hơn 0")
                continue
            return val
        except ValueError:
            print("Số ghế phải là số nguyên Vui lòng nhập lại")

def display_tickets(tickets):
    if not tickets:
        print("Hiện chưa có vé nào trong hệ thống")
        return

    print("--- DANH SÁCH VÉ ---")
    print(f"{'Mã Vé':<6} | {'Tên Khách Hàng':<15} | {'Giá Vé':<7} | {'Chỗ Ngồi':<8} | {'Trạng Thái'}")
    print("-" * 59)
    
    for ticket in tickets:
        try:
            tid = ticket["ticket_id"]
            name = ticket["buyer_name"]
            price = ticket["price"]
            status = ticket["status"]
            seat_tuple = ticket["seat"]
            seat_display = f"{seat_tuple[0]}-{seat_tuple[1]}"
            
            if status == "Cancelled":
                status_display = "Cancelled [ĐÃ HỦY]"
            else:
                status_display = status
                
            print(f"{tid:<6} | {name:<15} | {price:<7} | {seat_display:<8} | {status_display}")
            
        except KeyError as e:
            print("Lỗi Một vé đang bị thiếu dữ liệu, vui lòng kiểm tra lại")
            logging.error(f"Missing key while displaying ticket: {str(e)}")
            return
            
    logging.info("User viewed ticket list")

def book_ticket(tickets):
    print("--- ĐẶT VÉ MỚI ---")
    ticket_id = input("Nhập mã vé ").strip().upper()
    if not ticket_id:
        print("Mã vé không được để trống")
        return

    for ticket in tickets:
        if ticket.get("ticket_id") == ticket_id:
            print(f"Lỗi Mã vé {ticket_id} đã tồn tại")
            logging.warning(f"Duplicate ticket ID entered: {ticket_id}")
            return

    buyer_name = input("Nhập tên khách hàng ").strip()
    if not buyer_name:
        print("Tên khách hàng không được để trống")
        return

    price = get_valid_price()
    seat_area = input("Nhập khu vực ghế ").strip().upper()
    seat_num = get_valid_seat_number()

    new_ticket = {
        "ticket_id": ticket_id,
        "buyer_name": buyer_name,
        "price": price,
        "status": "Booked",
        "seat": (seat_area, seat_num)
    }
    tickets.append(new_ticket)
    print(f"Thành công Đã đặt vé {ticket_id} cho khách hàng {buyer_name}")
    logging.info(f"Booked new ticket {ticket_id} for {buyer_name}")

def change_seat(tickets):
    print("\n--- ĐỔI CHỖ NGỒI ---")
    ticket_id = input("Nhập mã vé cần đổi chỗ ").strip().upper()
    
    target_ticket = None
    for ticket in tickets:
        if ticket.get("ticket_id") == ticket_id:
            target_ticket = ticket
            break

    if not target_ticket:
        print(f"Không tìm thấy vé mang mã {ticket_id}")
        logging.warning(f"Change seat failed - Ticket {ticket_id} not found")
        return

    seat_area = input("Nhập khu vực ghế mới ").strip().upper()
    
    while True:
        try:
            seat_num = int(input("Nhập số ghế mới ").strip())
            break
        except ValueError:
            print("Số ghế phải là số nguyên Vui lòng nhập lại")

    target_ticket["seat"] = (seat_area, seat_num)
    print(f"Thành công Đã đổi chỗ vé {ticket_id} sang {seat_area}-{seat_num}")
    logging.info(f"Seat changed for ticket {ticket_id} to {seat_area}-{seat_num}")

def cancel_ticket(tickets):
    print("--- HỦY VÉ ---")
    ticket_id = input("Nhập mã vé cần hủy ").strip().upper()
    
    target_ticket = None
    for ticket in tickets:
        if ticket.get("ticket_id") == ticket_id:
            target_ticket = ticket
            break

    if not target_ticket:
        print(f"Không tìm thấy vé mang mã {ticket_id}")
        logging.warning(f"Cancel ticket failed - Ticket {ticket_id} not found")
        return

    if target_ticket["status"] == "Cancelled":
        print(f"Vé {ticket_id} đã ở trạng thái Cancelled trước đó")
        return

    target_ticket["status"] = "Cancelled"
    print(f"Thành công Vé {ticket_id} đã được hủy")
    logging.warning(f"Ticket {ticket_id} has been cancelled")

def calculate_revenue(tickets):
    print("--- BÁO CÁO DOANH THU ---")
    booked_count = 0
    cancelled_count = 0
    
    for ticket in tickets:
        if ticket.get("status") == "Booked":
            booked_count += 1
        elif ticket.get("status") == "Cancelled":
            cancelled_count += 1

    try:
        total_revenue = calculate_total_revenue(tickets)
    except KeyError as e:
        print("Lỗi Một vé đang bị thiếu dữ liệu doanh thu")
        logging.error(f"Missing key while calculating revenue: {str(e)}")
        print("Tổng doanh thu hợp lệ 0.0")
        return

    print(f"Tổng số vé đã đặt {booked_count}")
    print(f"Tổng số vé đã hủy {cancelled_count}")
    print(f"Tổng doanh thu hợp lệ {total_revenue:,}")
    logging.info(f"Revenue report generated. Total: {total_revenue}")

def run_app():
    while True:
        print("=== HỆ THỐNG QUẢN LÝ VÉ RIKKEI ESPORTS ===")
        print("1. Xem danh sách vé đã bán")
        print("2. Đặt vé mới")
        print("3. Đổi chỗ ngồi (Cập nhật vé)")
        print("4. Hủy vé")
        print("5. Báo cáo doanh thu")
        print("6. Thoát chương trình")
        print("========================================")
        
        choice = input("Chọn chức năng (1-6) ").strip()
        if choice == "1":
            display_tickets(ticket_db)
        elif choice == "2":
            book_ticket(ticket_db)
        elif choice == "3":
            change_seat(ticket_db)
        elif choice == "4":
            cancel_ticket(ticket_db)
        elif choice == "5":
            calculate_revenue(ticket_db)
        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý vé Rikkei Esports")
            logging.info("Ticket management system closed")
            break
        else:
            print("Lựa chọn không hợp lệ Vui lòng nhập từ 1 đến 6")

if __name__ == "__main__":
    run_app()