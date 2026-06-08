student = [
    {
    'id' :  'SV001',
    'name': 'Nguyen Van A ',
    'score_math': 8.5,
    'score_ly': 7.0,
    'score_hoa': 9.0,
    'average_score': 8.17,
    'akademic_ranking' : 'Giỏi'
    }
]

#tìm kiếm 
def find_student(student_list,id_input):
    for index, value in enumerate(student_list):
        if value['id'] == id_input:
            return index 
    return -1

# case 1: 
def render_list(student_list):
    print("danh sách sinh viên")
    for value in student_list: 
        print(f"{value['id']:<10} | {value['name']:<15} | {value['score_math']:<10} | {value['score_ly']:<10}| {value['score_hoa']:<10}| {value['average_score']:<10}|{value['akademic_ranking']:<10}")

# case 2
def receiving_students(student_list):
    create_id_student = input("Nhập id sinh viên mới được tiếp nhận : ").strip().upper()

    check = True
    if find_student(student_list,create_id_student) != -1:
        print("ID bị trùng và đã có")   
        check = False
        return

    if check : 
        create_name_student = input("Nhập tên sinh viên mới: ").strip().upper()
        create_score_math = int(input("Nhập điểm toán: "))
        create_score_ly = int(input("Nhập điểm lý: "))
        create_score_hoa = int(input("Nhập điểm hoá: "))
        create_average_score  = (create_score_math + create_score_ly + create_score_hoa) / 3
        

        new_list_student ={
            'id' :  create_id_student,
            'name': create_name_student,
            'score_math': int(create_score_math),
            'score_ly': int(create_score_ly),
            'score_hoa': int(create_score_hoa),
            'average_score': float(create_average_score),

        }
        student.append(new_list_student)
        print(f"THÀNH CÔNG:     đã thêm sinh viên {create_name_student} và thông tin học viên vào danh sách ")
        

def update_student(student_list):
    update_id = input("Nhập id sinh viên: ").strip().upper()

    check = True
    if find_student(student_list,update_id) != -1:
        print("Không tìm thấy id trong danh sách")
        check = False
        return 
    
    if check : 
        update_name = input("cật nhập tên mới sinh viên : ").strip().upper()
        update_math = input("Cật nhập điểm toán: ")
        update_ly = input("Cật nhập điểm ly: ")
        update_hoa = input("cật nhập điểm hoá : ")
        

        if not update_math.isdigit() and update_ly.isdigit() and update_hoa.isdigit():
            print("Nhập dữ liệu là số: ")
            return
        
        update_average = (update_math + update_ly + update_hoa) / 3

        new_list_update_student = {
                'id' : update_id,
                'name': update_name,
                'score_math': update_math,
                'score_ly' : update_ly,
                'score_hoa' : update_hoa,
                'average_score': update_average,
        }

# case 4

# case 7:
def avr (student_list):
    if avr >= 8.0:
        print("Giỏi")
    elif avr >=7.0:
        print("KHá")
    elif avr >= 5.0:
        print("Trung bình")
    elif avr < 5.0 :
        print("Yếu")

choice = 0 
while True: 
    choice = input('''
===================================
            menu
1-Hiển thị danh sách sinh viên 
2-Tiếp nhận sinh viên 
3-Cập nhật kết quả học tập 
4-Xoá sinh viên 
5-Tìm Kiếm sinh viên 
6-Thống kê sinh viên 
7-Phân loại học lực 
8-THoát
===================================
''')
    
    match choice  : 
        case '1': 
            print('')
            render_list(student)
        case '2':
            print('')
            receiving_students(student)
        case '3': 
            print('')
            update_student(student)