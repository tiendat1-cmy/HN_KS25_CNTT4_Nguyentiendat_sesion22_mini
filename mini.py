import logging

logging.basicConfig(
    filename=".log",
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    encoding= 'utf-8'
)


devices = [

    {'id': 'M01', 'location': 'Mechanical Shop A', 'old_index': 1200, 'new_index': 4500, 'status': 'Normal'},

    {'id': 'M02', 'location': 'Assembly Line B', 'old_index': 2300, 'new_index': 8500, 'status': 'Overload'}

]
# check trùng mã 
def trung_ma(devices,device_id):
    for device in devices:
        if device["id"].upper() == device_id.upper():
            return device
    return None
def negative_number(message):
    while True:
        try:
            value = int(input(message))
            if value < 0 :
                print("ERR-E03: Giá trị phải >= 0.")
                continue
            return value
        except ValueError:
            print("Vui lòng nhấp số hợp lệ !")
# hiển thị
def display_device (device):
    print("\n--- DANH SÁCH THIẾT BỊ GIÁM SÁT ---")
    if not device:
        print("Hệ thống chưa có thiết bị giám sát nào !")
    else:
        print(f" {'Mã TB':<6} | {'Vị TRÍ PHÂN XƯỞNG':<20} | {'CHỈ SỐ CŨ':<10} | {'CHỈ SỐ MỚI':<10} | {'TRẠNG THÁI':<15} ")
        print("-"*70)
        for val in device:
            device_id = val['id']
            location = val['location']
            old_index = val['old_index']
            new_index = val['new_index']
            status = val['status']
            print(f"{device_id:<6} | { location:<20} | {old_index:<10} | {new_index:<10} | {status :<6} ")
        print("-" * 70)

def update_device(device):
    print("\n -- CẬP NHẬT CHỈ SỐ ĐIỆN --")
    while True :
        device_id = input("Nhập mã thiết bị: ").strip().upper()
        device = trung_ma(devices,device_id)
        if device is None:
            print("ERR-E01: Không tìm thấy mã thiết bị!")
            logging.error(f"Không tìm thấy thiết bị: {device_id}")
            return
        break
    while True :
        old_index = negative_number("Nhập chỉ số cũ: ")
        new_index = negative_number("Nhập chỉ số mới: ")

        if new_index < old_index:
            print("ERR-E02: Chỉ số mới không được nhỏ hơn chỉ số cũ!")
            continue
        device["old_index"] = old_index
        device["new_index"] = new_index

        logging.info(
            f"Cập nhật chỉ số cho {device_id}: "
            f"{old_index} -> {new_index}"
        )
        print("Cập nhật chỉ số thành công !")
        break
def active_overload(devices):
    print("\n===== KÍCH HOẠT CẢNH BÁO =====")
    device_id = input("Nhập mã thiết bị")
    device = trung_ma(devices,device_id)

    if device is None:
        print("ERR-E01: Không tìm thấy mã thiết bị!")
        return
    if device["status"] == "Overload" :
        print("ERR-E04: Thiết bị đã ở trạng thái Overload!")
        return
    consumption = (device['new_index'] - device['old_index'])
    if consumption > 5000 :
        device["status"] = "Overload"
        logging.warning(f"Cảnh báo: Thiết bị {device_id} đã vượt ngưỡng tiêu thụ an toàn,chuyển sang {consumption} kwh")
        print(f"Thành công: Thiết bị {device_id} đã được kích hoạt trạng thái overload !")
    else :
        print("Thiết bị chưa vượt ngưỡng 5000 kWh.")
def calculate_enery(devices):
    total_consumption = 0
    for device in devices:
        total_consumption += (device["new_index"] - device["old_index"])
        unit_price = 3000
        total_cost = (total_consumption * unit_price)
        discount = 0
        if total_consumption >= 50000:
            discount = 3
        final_cost = (total_cost * (100 - discount)/100)
        return(total_consumption,
        discount,
        final_cost)
        

def main():
    while True:
        choice = input("""SMART ENERGY MONITOR - PHONG CO ĐIEN

1. Xem danh sách thiet bị giám sát
2. Cập nhat chi so đien tieu thụ (Check-in)
3. Kích hoạt trang thái cảnh báo qua tải
4. Tinh tong lượng đien & Chi phi năng lượng
5. Thoat chương trinh

Mời chon chức năng (1-5):""")
        match choice:
            case "1":
                display_device(devices)
            case "2" :
                update_device(devices)
            case "3":
                active_overload(devices)
            case "4" :
                total, discount, cost = calculate_enery(devices)

                print("\n===== BÁO CÁO NĂNG LƯỢNG =====")

                print(f"Tổng điện tiêu thụ: {total:,} kWh")
                print(f"Chiết khấu áp dụng: {discount}%")
                print(f"Tổng tiền sau chiết khấu: {cost:,.0f} VND")
            case "5":
                print("Cảm ơn bạn đã sử dụng phần mềm Smart Energy Monitor !")
                break
            case _ :
                print("Vui lòng nhập đúng định dạng và phải chọn từ (1-5) !")
                continue
if __name__ == "__main__" :
    main()