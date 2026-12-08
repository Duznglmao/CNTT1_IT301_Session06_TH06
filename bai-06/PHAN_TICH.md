# Phân tích và thiết kế: giá cổ phiếu SSI

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Thêm giá (nhập: chuỗi, nghiệp vụ: list + chuỗi) | " 101000 " → số nguyên 1000–10.000.000 | `Đã thêm phiên 11.` | Bẫy 5: ngoài khoảng hoặc không phải số nguyên ("500", "10000001", "1.5", "abc", rỗng, "-5000") in `Lỗi: Giá phải là số nguyên từ 1.000 đến 10.000.000`, list giữ nguyên |
| 2. Xem k phiên gần nhất (list + số nguyên k) | k = 3 trên 10 phiên mẫu | `102.800đ, 101.900đ, 103.500đ` rồi `Trung bình 3 phiên: 102.733đ` | Bẫy 3: k lớn hơn số phiên thì lấy tất cả và ghi đúng số phiên thật (`Trung bình 11 phiên: 99.790đ`); dữ liệu rỗng trả ([], None); bẫy 5: k = 0, "x" in `Lỗi: Số phiên phải là số nguyên dương` |
| 3. Mua bán tốt nhất (`best_trade(prices)` → bộ hoặc None) | list giá | `Mua phiên 4, bán phiên 10: lãi 8.100đ mỗi cổ phiếu.` | Bẫy 1: giá giảm dần, rỗng, một phiên in `Không có cách mua bán nào có lãi.`; bẫy 2: cùng lãi chọn bán sớm nhất rồi mua sớm nhất |
| 4. Đo hiệu năng | sizes = (50.000, 100.000, 200.000) | bảng `n \| best_trade (ms) \| getsizeof list giá (byte)` | — |
| 5. Thoát | "5" | `Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!` | menu sai in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```text
main()
    prices = make_prices()
    lặp vô hạn:
        in menu, đọc choice
        match choice:
            "1": đọc text -> add_price(prices, text)
                 thành công: in "Đã thêm phiên <n>."
                 ValueError: in "Lỗi: <thông báo>"
            "2": đọc text -> k = int(text), k <= 0 thì báo "Lỗi: Số phiên phải là số nguyên dương"
                 (recent, average) = recent_average(prices, k)
                 in các giá recent theo định dạng tiền, in "Trung bình <số phiên thật> phiên: <average>"
            "3": deal = best_trade(prices)
                 deal is None -> "Không có cách mua bán nào có lãi."
                 ngược lại -> "Mua phiên <a>, bán phiên <b>: lãi <tiền> mỗi cổ phiếu."
            "4": in header, duyệt benchmark(SIZES) in từng dòng n | ms | byte
            "5": in lời chào, thoát vòng lặp
            _:   in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

Hàm nghiệp vụ không gọi input/print; lỗi dữ liệu tung ValueError với đúng thông báo của đề, main bắt và in tiền tố "Lỗi: ". Chương trình không bao giờ dừng vì dữ liệu sai.

## 3. Thử mọi cặp và một lượt duyệt

| Cách | Số phép so sánh | Big-O | Ước tính 500.000 phiên |
|---|---|---|---|
| Thử mọi cặp | n·(n−1)/2 | O(n²) | 124.999.750.000 cặp; đo thật brute trên 10.000 phiên hết 3,9 s, suy ra ≈ 2,7 giờ |
| Một lượt | n−1 phép lãi + n−1 phép đổi thấp nhất | O(n) | 500.000 phiên đo thật **0,051 s** |

Bí quyết một lượt: khi đứng ở phiên bán i, cách lãi nhất là mua ở phiên thấp nhất trong các phiên trước i. Duyệt từ trái sang, giữ hai biến: `min_price`/`min_index` của đoạn đã qua. Giá trị thấp nhất chỉ đổi khi gặp giá **nhỏ hơn hẳn** (`<`), nên luôn là phiên sớm nhất đạt mức thấp; lãi chỉ đổi khi **lớn hơn hẳn** nên cùng lãi giữ nguyên cặp tìm thấy trước — đúng quy tắc bán sớm nhất, mua sớm nhất.

Chạy tay trên 10 phiên mẫu (giá mẫu FPT; "thấp nhất đến đây" tính cả phiên đang xét, dùng cho phiên bán kế tiếp):

| Phiên | Giá | Phiên thấp nhất đến đây | Lãi tốt nhất |
|---|---|---|---|
| 1 | 97.500 | phiên 1 (97.500) | — |
| 2 | 98.200 | phiên 1 (97.500) | mua 1 bán 2: 700 |
| 3 | 96.800 | phiên 3 (96.800) | mua 1 bán 2: 700 |
| 4 | 95.400 | phiên 4 (95.400) | mua 1 bán 2: 700 |
| 5 | 99.100 | phiên 4 (95.400) | mua 4 bán 5: 3.700 |
| 6 | 101.300 | phiên 4 (95.400) | mua 4 bán 6: 5.900 |
| 7 | 100.200 | phiên 4 (95.400) | mua 4 bán 6: 5.900 |
| 8 | 102.800 | phiên 4 (95.400) | mua 4 bán 8: 7.400 |
| 9 | 101.900 | phiên 4 (95.400) | mua 4 bán 8: 7.400 |
| 10 | 103.500 | phiên 4 (95.400) | mua 4 bán 10: **8.100** |

Về đích (4, 10, 8.100) — khớp test và khớp kịch bản menu.

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo: Python 3.14.10, laptop i5-13420H, `benchmark((50000, 100000, 200000))` number=5, timeit gọi trực tiếp từ tệp nghiệm thu.

| n | best_trade (ms) | getsizeof (byte) |
|---|---|---|
| 50.000 | 5,24 | 444.376 |
| 100.000 | 9,53 (x1,8) | 800.984 (x1,8) |
| 200.000 | 19,91 (x2,1) | 1.624.056 (x2,0) |

n gấp đôi thì thời gian gấp đôi và byte cấp list cũng gấp đôi: đúng dấu hiệu O(n) của một lượt duyệt và của bộ nhớ list — khác hẳn thử mọi cặp (n gấp đôi thì thời gian gấp bốn). dao động giữa các lần chạy là nhiễu nhiệt của máy, không phải đổi độ phức tạp (lần chạy khác: 6,86 / 15,01 / 20,61 ms).

`getsizeof` của list giá **không** tính bộ nhớ các số nguyên bên trong: nó chỉ đếm bản thân object list — đầu mục 56 byte cộng mảng ô chứa *tham chiếu*, mỗi ô 8 byte (kèm phần cấp phát dôi theo luật mở rộng list, nên 100.000 phần tử chiếm 800.984 byte chứ không phải 56 + 800.000). Các số 50.000–80.000đ là object int riêng (~28 byte mỗi số) nằm ngoài phép đo: list 200.000 số thật tế ngốn thêm khoảng 200.000 × 28 ≈ 5,6 MB nữa.
