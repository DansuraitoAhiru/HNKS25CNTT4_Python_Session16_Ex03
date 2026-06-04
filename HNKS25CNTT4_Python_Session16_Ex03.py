# validate_gender(gender_input)
# Input: chuỗi giới tính (str).
# Output: True nếu là "Nam" hoặc "Nu", ngược lại trả về False
# find_patient_index(patient_id, patient_list)
# Input: mã bệnh nhân (str) và danh sách bệnh nhân (list)
# Output: vị trí index của bệnh nhân trong danh sách (int), hoặc -1 nếu không tìm thấy
# display_patients(patient_list)
# Input: danh sách bệnh nhân (list)
# Output: không trả về giá trị, chỉ hiển thị dữ liệu
# add_patient(patient_list)
# Input: danh sách bệnh nhân (list)
# Output: không trả về giá trị, thêm bệnh nhân mới vào danh sách
# update_patient(patient_list)
# Input: danh sách bệnh nhân (list)
# Output: không trả về giá trị, cập nhật chẩn đoán bệnh
# search_by_disease(patient_list)
# Input: danh sách bệnh nhân (list)
# Output: không trả về giá trị, hiển thị kết quả tìm kiếm và thống kê

# Đề xuất giải pháp
# Dữ liệu bệnh nhân được lưu bằng List lồng nhau, mỗi bệnh nhân là một list con gồm: Mã BN, Họ tên, Giới tính, Chẩn đoán bệnh
# String được dùng để nhập liệu, chuẩn hóa (strip(), upper(), title(), capitalize()) và tìm kiếm (lower())
# List được dùng để lưu trữ và quản lý toàn bộ bệnh nhân
# Khi truyền patient_list vào hàm, Python truyền tham chiếu đến đối tượng List. Vì vậy các thao tác như append() hoặc cập nhật phần tử sẽ làm thay đổi trực tiếp danh sách gốc mà không cần return lại danh sách

patients = [
	["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
	["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]

def display_patients(patient_list):
    if not patient_list:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return

    print("----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
    for index, patient in enumerate(patient_list):
        print(f"{index+1}. Mã: {patient[0]:<7} | Tên: {patient[1]:<15} | Giới tính: {patient[2]:<5} | Bệnh: {patient[3]}")

def validate_gender(gender_input):
    if gender_input != "Nam" and gender_input != "Nu":
        return False
    return True

def find_patient_index(id, patient_list):
    for index, patient in enumerate(patient_list):
        if patient[0] == id:
            return index
    return -1

def add_patient(patient_list):
    print("----- TIẾP NHẬN BỆNH NHÂN MỚI -----")
    while True:
        add_id = input("Nhập mã bệnh nhân: ").strip().upper()

        if add_id == "":
            print("Mã bệnh nhân không được để trống!")
            continue

        if find_patient_index(add_id, patient_list) != -1:
            print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
            continue
        break

    while True:
        name = " ".join(input("Nhập tên bệnh nhân: ").split()).title()

        if name == "":
            print("Tên bệnh nhân không được để trống!")
            continue
        break

    while True:
        gender = input("Nhập giới tính (Nam/Nu): ").strip().capitalize()

        if not validate_gender(gender):
            print("\nGiới tính không hợp lệ. Vui lòng nhập lại!")
            continue
        break

    while True:
        disease = input("Nhập chẩn đoán bệnh: ").strip().capitalize()

        if disease == "":
            print("Chẩn đoán bệnh không được để trống!")
            continue
        break

    new_patient = [add_id, name, gender, disease]
    patient_list.append(new_patient)
    print("Tiếp nhận bệnh nhân thành công!")
        
def update_diagnosis(patient_list):
    print("----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")
    while True:
        update_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()

        if update_id == "":
            print("Mã bệnh nhân không được để trống!")
            continue
        break
    
    index = find_patient_index(update_id, patient_list)
    if index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {update_id}!")
    else:
        old_diagnosis = patient_list[index][3]
        print(f"Tìm thấy bệnh nhân: {patient_list[index][1]}")
        print(f"Chẩn đoán hiện tại: {old_diagnosis}")

        while True:
            new_diagnosis = input("Nhập chẩn đoán mới: ").strip().capitalize()

            if new_diagnosis == "":
                print("Chẩn đoán bệnh không được để trống!")
                continue
            break
        
        patient_list[index][3] = new_diagnosis
        print("Cập nhật chẩn đoán bệnh thành công!")

def search_by_disease(patient_list):
    print("----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")

    while True:
        keyword = input("Nhập từ khóa tên bệnh: ").strip()

        if keyword == "":
            print("Từ khóa tìm kiếm không được để trống!")
            continue
        break

    print("Kết quả tìm kiếm:")

    count = 0
    index = 1

    for patient in patient_list:
        if keyword.lower() in patient[3].lower():
            print(f"{index}. Mã: {patient[0]:<7} | Tên: {patient[1]:<20} | Giới tính: {patient[2]:<5} | Bệnh: {patient[3]}")
            index += 1
            count += 1

    if count == 0:
        print("Không tìm thấy bệnh nhân nào phù hợp.")

    print(f"\nCó tổng cộng {count} bệnh nhân mắc bệnh liên quan đến '{keyword}'.")
        

def main():
    while True:
        choice = input('''
===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====
1. Hiển thị danh sách bệnh nhân
2. Tiếp nhận bệnh nhân mới
3. Cập nhật chẩn đoán bệnh theo mã BN
4. Tìm kiếm và thống kê theo tên bệnh
5. Thoát chương trình
===========================================
Nhập lựa chọn của bạn: ''').strip()
        
        match choice:
            case "1":
                display_patients(patients)

            case "2":
                add_patient(patients)

            case "3":
                update_diagnosis(patients)

            case "4":
                search_by_disease(patients)

            case "5":
                print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")
main()