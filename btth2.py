saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:

    print('''
===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====
1. Xem danh sách sổ tiết kiệm
2. Mở sổ tiết kiệm mới
3. Cập nhật thông tin sổ tiết kiệm
4. Tất toán hoặc xóa sổ tiết kiệm
5. Tính lãi dự kiến khi đến hạn
6. Kiểm tra điều kiện rút trước hạn
7. Thoát chương trình
''')
    
    choice = input('Nhập lựa chọn của bạn: ')

    if not choice.isdigit():
        print('Lựa chọn không hợp lệ, vui lòng nhập lại')
        continue

    choice = int(choice)

    match choice:

        case 1:

            if len(saving_accounts) == 0:
                print('Danh sách sổ tiết kiệm hiện đang trống')
                continue

            for index, account in enumerate(saving_accounts, start = 1):
                print(f'{index}. Mã số: {account['account_id']} | Khách hàng: {account['customer_name']} | Số tiền gửi: {account['balance']} | Kỳ hạn: {account['term_months']} tháng | Lãi suất: {account['interest_rate']} | Trạng thái: {account['status']}')

        case 2:
            
            account_id = input('Nhập mã sổ tiết kiệm: ').strip().upper()

            is_existed = False
            for account in saving_accounts:

                if account_id == account["account_id"]:
                    is_existed = True
                    break

            if is_existed:
                print('Mã sổ tiết kiệm không được trùng')
                continue

            customer_name = input('Nhập tên khách hàng: ').strip()

            if not customer_name:
                print('Tên khách hàng không được để trống: ')
                continue

            money = input('Nhập số tiền gửi: ')
            term_months = input('Nhập kì hạn gửi theo tháng: ')

            if not money.isdigit() or int(money) < 0 or not term_months.isdigit() or int(term_months) < 0:
                print('Số tiền gửi hoặc kỳ hạn không hợp lệ')
                continue

            interest_rate = float(input('Nhập lãi suất năm: '))

            if interest_rate < 0:
                print('Lãi suất không hợp lệ!')
                continue

            new_account = {
                "account_id": account_id,
                "customer_name": customer_name,
                "balance": money,
                "term_months": term_months,
                "interest_rate": interest_rate
            }  

            new_account.setdefault('status', 'active')

            saving_accounts.append(new_account)

            print('Mở thành công !')

        case 3:

            account_id = input('Nhập mã sổ tiết kiệm cần cập nhật: ').strip().upper()

            is_existed = False
            is_actived = False
            for account in saving_accounts:
                if account_id == account['account_id']:
                    is_existed = True

                    if account['status'] == 'active':

                        is_actived = True

                        new_customer_name = input('Nhập tên khách hàng mới: ').strip()

                        if not new_customer_name:
                            print('Không được để trống')
                            break

                        new_money = int(input('Nhập số tiền gửi: '))

                        if new_money < 0:
                            print('Số tiền không được nhỏ hơn 0')
                            break

                        new_term_months = int(input('Nhập kỳ hạn mới theo tháng: '))

                        if new_term_months < 0:
                            print('Kì hạn không được nhỏ hơn 0')
                            break

                        new_interest_rate = float(input('Nhập lãi suất năm mới: '))

                        if new_interest_rate < 0:
                            print('Lãi suất không được nhỏ hơn 0')
                            break

                        account['customer_name'] = new_customer_name
                        account['balance'] = new_money
                        account['term_months'] = new_term_months
                        account['interest_rate'] = new_interest_rate

                        print('Cập nhật thành công !')
                    break

            if not is_existed:
                print('Không tìm thấy mã sổ tiết kiệm!')
            elif not is_actived:
                print('Không thể cập nhật sổ tiết kiệm đã tất toán!')

        case 4:

            account_id = input('Nhập mã sổ tiết kiệm cần tất toán/xóa: ').strip().upper()


            is_existed = False
            for account in saving_accounts:
                if account_id == account['account_id']:
                    is_existed = True
                    account['status'] = 'closed'
                    print('Cập nhật thành công !')
                    break

            if not is_existed: 
                print('Không tìm thấy mã sổ tiết kiệm!')

        case 5: 

            account_id = input('Nhập mã sổ tiết kiệm cần tính lãi: ').strip().upper()

            is_existed = False
            is_actived = False
            for account in saving_accounts:
                if account_id == account['account_id']:
                    is_existed = True

                    if account['status'] == 'active':
                        is_actived = True

                        interest_money = account['balance'] * account['interest_rate'] / 100 * account['term_months'] / 12
                        total = account['balance'] + interest_money

                        print('Tiền lãi dự kiến:', interest_money)
                        print('Tổng tiền đến khi hết hạn:', total)

                    break

            if not is_existed:
                print('Không tìm thấy mã sổ tiết kiệm!')
            elif not is_actived:
                print('Không thể cập nhật sổ tiết kiệm đã tất toán!')

        case 6:
            
            account_id = input('Nhập mã sổ tiết kiệm cần kiểm tra: ').strip().upper()

            sent_months = input('Nhập số tháng thực gửi: ')

            if not sent_months.isdigit() or int(sent_months) <= 0:
                print('Số tháng thực gửi phải là số nguyên dương!')
                continue

            sent_months = int(sent_months)

            is_existed = False
            is_actived = False

            for account in saving_accounts:

                if account_id == account['account_id']:

                    is_existed = True

                    if account['status'] == 'active':

                        is_actived = True

                        if sent_months < account['term_months']:

                            interest_money = account['balance'] * 0.5 / 100 * sent_months / 12
                            total_money = account['balance'] + interest_money

                            print('Khách hàng rút trước hạn!')
                            print('Lãi suất áp dụng: 0.5%/năm')
                            print('Tiền lãi thực nhận:', interest_money)
                            print('Tổng tiền thực nhận:', total_money)

                        else:

                            interest_money = account['balance'] * account['interest_rate'] / 100 * sent_months / 12
                            total_money = account['balance'] + interest_money

                            print('Khách hàng đủ điều kiện hưởng lãi đúng hạn!')
                            print('Lãi suất áp dụng:', account['interest_rate'], '%/năm')
                            print('Tiền lãi thực nhận:', interest_money)
                            print('Tổng tiền thực nhận:', total_money)

                    break

            if not is_existed:
                print('Không tìm thấy mã sổ tiết kiệm!')
            elif not is_actived:
                print('Không thể kiểm tra sổ tiết kiệm đã tất toán!')

        case 7:

            print('Cảm ơn bạn đã sử dụng hệ thống!')
            break


        case _: 
            print('Lựa chọn không hợp lệ, vui lòng nhập lại')