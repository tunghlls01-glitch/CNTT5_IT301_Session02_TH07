# Phân tích và thiết kế: đối soát VNPAY

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
|1. Xem tóm tắt 2 sổ | Hai sổ hiện tại là list. Mỗi giao dịch đang có mã và số tiền | Mỗi sổ in một dòng gồm số giao dịch và tổng tiền | Sổ rỗng in 0 giao dịch, tổng 0đ |
| 2. Thêm giao dịch | Sổ được chọn, mã giao dịch và số tiền đều nhập dạng str | Ví dụ Đã thêm VP1005 560.000đ. Sổ có 6 giao dịch. | Chọn sai sổ in Lựa chọn không hợp lệ. Mã sai in Lỗi: Mã giao dịch phải gồm VP và 4 chữ số trở lên. Mã trùng in Lỗi: Mã <MÃ> đã có trong sổ. Tiền sai in Lỗi: Số tiền phải là số nguyên dương |
| 3. Đối soát | Hai sổ list và lựa chọn giải pháp 1 hoặc 2 str | In ba dòng gồm Chỉ có ở hệ thống, Chỉ có ở ngân hàng và Lệch số tiền. Mã trong mỗi nhóm xếp tăng dần. | Hai sổ khác thứ tự vẫn được so theo mã và giữ nguyên thứ tự gốc. Nếu một sổ rỗng, mọi mã của sổ còn lại vào nhóm tương ứng. Nhóm rỗng in không có. Chọn sai in Lựa chọn không hợp lệ |
| 4. Đo so sánh hai giải pháp | Kích thước 1000, 2000, 4000 int. Chương trình tự tạo hai sổ giả lập cho mỗi kích thước | In bảng thời gian của cả hai giải pháp theo mili giây và tỉ lệ so với dòng trước | Dòng đầu chỉ in thời gian vì chưa có dòng trước để tính tỉ lệ. |
| 5. Thoát | Lựa chọn 5 str | In Đã lưu biên bản đối soát. Tạm biệt! rồi kết thúc |  |
| Chọn sai ở menu chính | Ví dụ 0, abc hoặc chuỗi rỗng str |  | In Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. rồi hiện lại menu chính |
## 2. Luồng chương trình
dữ liệu mẫu là make_book()
Hiện menu chính và đọc lựa chọn
Nếu chọn 1, tính và in tóm tắt của hai sổ
Nếu chọn 2, chọn sổ rồi nhập mã và số tiền để thêm giao dịch
Nếu chọn 3, chọn giải pháp rồi đối soát và in ba nhóm kết quả
Nếu chọn 4, dùng timeit đo hai giải pháp và in bảng
Nếu chọn 5, in lời chào và kết thúc vòng lặp
Nếu chọn sai, in thông báo lỗi
## 3. Hai giải pháp đối soát

### Giải pháp 1
Với mỗi mã bên hệ thống, tìm mã đó trong sổ ngân hàng. Nếu tìm thấy, so sánh số tiền. Sau đó duyệt theo chiều ngược lại để tìm các mã chỉ có ở ngân hàng.
Với từng giao dịch hệ thống:
    Dò sổ ngân hàng để tìm cùng mã
    Nếu không tìm thấy, thêm mã vào nhóm chỉ có ở hệ thống
    Nếu tìm thấy nhưng khác số tiền, lưu mã và cả hai số tiền
Với từng giao dịch ngân hàng:
    Dò sổ hệ thống để tìm cùng mã
    Nếu không tìm thấy, thêm mã vào nhóm chỉ có ở ngân hàng
Sắp xếp ba nhóm theo mã và trả về kết quả
Trên dữ liệu mẫu, khi dò VP1003, chương trình tìm thấy mã này ở cả hai sổ nhưng số tiền là 89.000đ và 98.000đ. Dò VP1005 bên hệ thống không tìm thấy mã trùng. Dò theo chiều ngược lại tìm được VP1004 chỉ có ở ngân hàng.
### Giải pháp 2
Tạo hai danh sách đã sắp xếp theo mã bằng sorted(). Việc này giữ thứ tựghi nhận của hai sổ gốc. Dùng i và j để theo dõi vị trí đang xét trong mỗi danh sách.
Sắp xếp bản sao của hai sổ theo mã
Đặt i = 0 và j = 0
Trong khi cả hai sổ còn giao dịch:
    Nếu mã hệ thống nhỏ hơn mã ngân hàng:
        Ghi mã hệ thống vào nhóm chỉ có ở hệ thống và tăng i
    Nếu mã ngân hàng nhỏ hơn mã hệ thống:
        Ghi mã ngân hàng vào nhóm chỉ có ở ngân hàng và tăng j
    Nếu hai mã bằng nhau:
        Nếu số tiền khác nhau, lưu mã và cả hai số tiền
        Tăng cả i và j
Đưa các mã còn lại của sổ chưa duyệt hết vào nhóm tương ứng
Trả về ba nhóm kết quả
Sau khi sắp xếp, hai sổ mẫu có thứ tự như sau.
Hệ thống: VP1001 VP1002 VP1003 VP1005 VP1006
Ngân hàng: VP1001 VP1002 VP1003 VP1004 VP1006
VP1003 = VP1003 thì ghi lệch tiền và tiến cả hai con trỏ
VP1005 > VP1004 thì ghi VP1004 chỉ có ở ngân hàng và tiến con trỏ ngân hàng
VP1005 < VP1006 thì ghi VP1005 chỉ có ở hệ thống và tiến con trỏ hệ thống
VP1006 = VP1006 thì số tiền khớp, tiến cả hai con trỏ
## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | O(n^2) vì mỗi mã có thể phải dò qua cả sổ bên kia. Ở mốc 4.000, mất 634,7 ms | O(n log n) để sắp xếp, sau đó O(n) để duyệt hai sổ. Ở mốc 4.000, mất 2,5 ms |
| Bộ nhớ phụ | Có thể cần O(k) bộ nhớ tạm khi sắp xếp ba nhóm kết quả | Cần O(n) bộ nhớ phụ để tạo hai danh sách đã sắp xếp |
| Độ dễ đọc | Dễ theo dõi vì mỗi vòng lặp tìm một mã cụ thể | Cần theo dõi hai con trỏ và ba trường hợp so sánh mã |
| Dễ bảo trì | Cần kiểm tra cả lượt dò hệ thống sang ngân hàng và lượt dò ngân hàng sang hệ thống | Cần kiểm tra cách tăng con trỏ và cách xử lý giao dịch còn lại khi một sổ đã hết |
| Phù hợp ngày sale | Thời gian tăng gần gấp 4 khi kích thước hai sổ tăng gấp đôi trong lần đo | Phù hợp với sổ lớn vì sau khi sắp xếp, hai con trỏ chỉ tiến về phía trước|

Phiên bản Python, máy đo:

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 1.000 | 39,0 | 0,9 |
| 2.000 | 145,5 (x3,7) | 1,3 (x1,5) |
| 4.000 | 634,7 (x4,4) | 2,5 (x2,0) |

Lựa chọn và lý do: Tôi chọn giải pháp 2 cho ngày sale. Ở mốc 4.000, giải pháp 2 mất khoảng
2,5 ms so với 634,7 ms của giải pháp 1. Trong 5 lần chạy thử với make_big_books(100_000), giải pháp 2 mất từ 0,124 đến 0,160 giây mỗi lần, đạt yêu cầu dưới 2 giây. Giải pháp này dùng thêm bộ nhớ cho hai danh sách đã sắp xếp và giữ được thứ tự ghi nhận của hai sổ gốc.
