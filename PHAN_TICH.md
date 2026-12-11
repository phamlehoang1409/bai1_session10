Phân tích lỗi: kiểm tra dấu ngoặc trong mẫu tin nhắn

1. matches của mã hiện tại và cách viết lại
Với ngoặc nhọn mở và ngoặc vuông đóng, hàm matches hiện tại trả về True vì chỉ kiểm tra ký tự đầu nằm trong nhóm ngoặc mở và ký tự sau nằm trong nhóm ngoặc đóng mà không kiểm tra cùng cặp.
Viết lại: chỉ trả về True khi open_ch và close_ch ghép đúng thành một trong ba cặp ngoặc tròn, ngoặc vuông hoặc ngoặc nhọn.

2. Chạy tay mẫu thiếu dấu đóng
Mẫu: Đơn rồi ngoặc tròn mở rồi dự kiến rồi ngoặc nhọn mở rồi ngay rồi ngoặc nhọn đóng.
Khi gặp ngoặc tròn mở: ngăn xếp chứa ngoặc tròn mở.
Khi gặp ngoặc nhọn mở: ngăn xếp chứa ngoặc tròn mở và ngoặc nhọn mở.
Khi gặp ngoặc nhọn đóng: lấy ngoặc nhọn mở ra khớp cặp, ngăn xếp còn lại ngoặc tròn mở.
Hết chuỗi, ngăn xếp vẫn còn một phần tử là ngoặc tròn mở nhưng mã cũ trả về True ở dòng cuối nên báo nhầm là hợp lệ.

3. Chạy tay mẫu đóng thừa và cách sửa
Mẫu: Hoàn tiền rồi ngoặc tròn đóng rồi cho đơn và mã đơn.
Ngay khi gặp ngoặc tròn đóng đầu tiên, ngăn xếp đang rỗng nên dòng top = stack.pop báo lỗi IndexError: pop from empty list.
Cách sửa: kiểm tra if not stack: return False trước khi gọi pop.

4. Ba kiểu sai và ba dòng xử lý
Đóng thừa: xử lý ở dòng kiểm tra ngăn xếp rỗng if not stack: return False.
Lệch cặp: xử lý ở dòng kiểm tra khớp cặp if not matches: return False.
Mở thừa: xử lý ở dòng cuối hàm return len của stack == 0.

5. Số lần push, pop và Big-O
Với mẫu dài n ký tự, hàm thực hiện nhiều nhất n lần push và nhiều nhất n phần 2 lần pop nếu cân bằng, tổng số thao tác push và pop không quá n.
Big-O thời gian là O n vì duyệt một lượt qua từng ký tự; bộ nhớ phụ là O n do ngăn xếp chứa tối đa n dấu ngoặc mở.

6. Năm bộ dữ liệu thử
Chuỗi rỗng: mong đợi True, sau sửa ra True.
Chuỗi lồng chéo mở tròn, mở vuông, đóng tròn, đóng vuông: mong đợi False, sau sửa ra False.
Chuỗi đóng tròn trước rồi mở tròn: mong đợi False, sau sửa ra False.
Chuỗi lồng ba tầng mở tròn, mở vuông, mở nhọn, đóng nhọn, đóng vuông, đóng tròn: mong đợi True, sau sửa ra True.
Chuỗi chỉ có dấu mở gồm mở tròn và mở vuông: mong đợi False, sau sửa ra False.

7. Đề xuất chỉ đếm số dấu mở và số dấu đóng
Cách đếm chỉ kiểm tra số lượng bằng nhau là sai với mẫu có dấu đóng tròn đứng trước dấu mở tròn: có 1 dấu mở và 1 dấu đóng bằng nhau nhưng sai thứ tự đóng mở.
