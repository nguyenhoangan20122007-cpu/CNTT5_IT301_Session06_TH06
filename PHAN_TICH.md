Phân tích và thiết kế SSI Price Lab CLI

Danh sách giá đóng cửa lưu các số nguyên tính bằng đồng, phiên cũ ở đầu và phiên mới ở cuối. Chương trình bắt đầu với bản sao giá của mười phiên FPT mẫu. Số phiên hiển thị bắt đầu từ 1.

Chức năng 1 – Thêm giá phiên mới

Người dùng nhập giá dưới dạng văn bản. Chương trình chuyển thành số nguyên, kiểm tra khoảng 1.000 đến 10.000.000 đồng, rồi thêm giá vào cuối và trả số thứ tự phiên mới. Ví dụ, nhập 101000 vào dãy mẫu sẽ in Đã thêm phiên 11. Giá ngoài khoảng, chuỗi rỗng, số thập phân hoặc giá trị không đọc được như số nguyên cho thông báo Lỗi: Giá phải là số nguyên từ 1.000 đến 10.000.000. Dãy giá giữ nguyên khi nhập sai.

Chức năng 2 – Xem k phiên gần nhất

Người dùng nhập k là số nguyên dương. Hàm recent_average trả bản sao của tối đa k giá cuối theo thứ tự từ cũ đến mới, kèm giá trung bình làm tròn xuống bằng phép chia nguyên. Chọn ba phiên cuối của mẫu cho 102.800đ, 101.900đ, 103.500đ và Trung bình 3 phiên: 102.733đ. Với k lớn hơn độ dài danh sách, chương trình lấy toàn bộ và in số phiên thực tế. Danh sách rỗng cho kết quả ([], None) và menu in Chưa có giá phiên nào. Nếu k không phải số nguyên dương, menu in Lỗi: Số phiên phải là số nguyên dương.

Chức năng 3 – Tìm cặp phiên có lãi cao nhất

Hàm best_trade nhận danh sách giá, trả bộ ba số nguyên gồm phiên mua, phiên bán và lãi. Phiên bán luôn sau phiên mua. Nếu nhiều cặp có cùng mức lãi, ưu tiên phiên bán sớm nhất, sau đó phiên mua sớm nhất. Với dãy [5000, 3000, 3000, 6000, 6000], kết quả là (2, 4, 3000). Với dãy giảm dần, dãy đi ngang, danh sách rỗng hoặc chỉ có một phiên, hàm trả None và menu in Không có cách mua bán nào có lãi.

Chức năng 4 – Đo hiệu năng

Chọn mục 4 để tạo dữ liệu giả lập 50.000, 100.000 và 200.000 phiên. Hàm benchmark trả một bộ gồm số phiên, thời gian trung bình của một lần gọi best_trade tính bằng mili giây và số byte do sys.getsizeof trả về cho list giá. Menu in bảng và tỉ lệ thời gian so với cỡ dữ liệu trước đó. Dữ liệu được tạo trước khi bấm giờ.

Chức năng 5 – Thoát

Chọn mục 5 để in Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt! và kết thúc.

Luồng chương trình

Khởi tạo dãy giá mẫu, in menu và đọc lựa chọn. Gọi chức năng tương ứng rồi in kết quả. Nếu dữ liệu nhập gây ValueError, in thông báo với tiền tố Lỗi: và quay lại menu. Mục ngoài phạm vi cho thông báo Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. Sau mỗi lượt, chương trình hiển thị lại menu cho đến khi chọn thoát.

Thử mọi cặp và duyệt một lượt

Cách thử mọi cặp xét phiên bán từ cũ đến mới và thử mọi phiên mua trước đó. Mỗi cặp thực hiện một phép trừ và một phép so sánh lãi với mức tốt nhất. Có n(n − 1)/2 cặp và số phép so sánh lãi bằng số cặp.

Cách một lượt ghi nhớ giá thấp nhất đã thấy và phiên sớm nhất có giá đó. Với mỗi phiên từ phiên 2, dùng giá thấp nhất trước phiên hiện tại để tính lãi và chỉ cập nhật kết quả khi lãi tăng. Sau khi xét bán mới xét cập nhật giá mua, nên phiên hiện tại không thể đứng ở cả hai đầu cặp. So sánh giá mua bằng dấu nhỏ hơn giữ phiên mua sớm nhất khi giá bằng nhau. So sánh lãi bằng dấu lớn hơn giữ phiên bán sớm nhất khi lãi bằng nhau.

Cách | Số phép so sánh chính | Thời gian và bộ nhớ phụ | Thời gian ở 500.000 phiên

Thử mọi cặp | n(n − 1)/2, tức 124.999.750.000 | O(n²) thời gian, O(1) bộ nhớ phụ | Ước tính 25.721 giây, khoảng 7,14 giờ.

Duyệt một lượt | 2(n − 1), tức 999.998 | O(n) thời gian, O(1) bộ nhớ phụ | Đo được khoảng 147,06 ms.

Ước tính cách thử mọi cặp dùng trung vị ba lần đo tại 4.000 phiên, khoảng 1,64574 giây cho 7.998.000 cặp. Nhân theo tỉ lệ số cặp giữa 500.000 và 4.000 phiên cho kết quả trên. Thời gian 147,06 ms là trung vị bảy đợt đo trực tiếp, mỗi đợt gọi hàm năm lần trên cùng dãy 500.000 phiên.

Chạy tay best_trade trên mười phiên mẫu

Phiên | Giá (đồng) | Phiên thấp nhất đến đây | Lãi tốt nhất (đồng) | Cặp mua → bán

1 | 97.500 | 1 | 0 | Chưa có cặp

2 | 98.200 | 1 | 700 | 1 → 2

3 | 96.800 | 3 | 700 | 1 → 2

4 | 95.400 | 4 | 700 | 1 → 2

5 | 99.100 | 4 | 3.700 | 4 → 5

6 | 101.300 | 4 | 5.900 | 4 → 6

7 | 100.200 | 4 | 5.900 | 4 → 6

8 | 102.800 | 4 | 7.400 | 4 → 8

9 | 101.900 | 4 | 7.400 | 4 → 8

10 | 103.500 | 4 | 8.100 | 4 → 10

Kết quả cuối là Mua phiên 4, bán phiên 10: lãi 8.100đ mỗi cổ phiếu.

Số đo chức năng 4

Máy kiểm tra chạy CPython 3.12.14 trên Windows 64 bit. Bảng dùng trung vị của bảy đợt benchmark. Mỗi đợt đo năm lần gọi ở mỗi cỡ dữ liệu rồi chia cho năm. Tỉ lệ được tính từ số đo trước khi làm tròn.

n | best_trade (ms) | getsizeof list giá (byte) | Tỉ lệ thời gian | Tỉ lệ kích thước

50.000 | 5,7676 | 444.376 | Mốc đầu | Mốc đầu

100.000 | 9,1002 | 800.984 | 1,578 lần | 1,802 lần

200.000 | 21,6656 | 1.624.056 | 2,381 lần | 2,028 lần

Qua cả dải đo, số phiên tăng bốn lần và thời gian tăng khoảng 3,76 lần. Tỉ lệ riêng giữa hai cỡ liền nhau có thể dao động do tải máy và bộ nhớ đệm. Số lần thực hiện thân vòng lặp tăng theo n.

sys.getsizeof tính phần bộ nhớ trực tiếp của list, gồm thông tin quản lý và vùng chứa các tham chiếu đến phần tử. Các đối tượng số nguyên bên trong có bộ nhớ riêng và không được tính vào số byte này. Dung lượng dành sẵn của list cũng làm tỉ lệ kích thước dao động quanh hai lần. Phần bộ nhớ đó thuộc dữ liệu đầu vào, còn best_trade chỉ dùng một số lượng biến cố định.
