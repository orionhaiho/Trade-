# BTF Order Flow

Chỉ báo Pine cho [BTF Chart Pro](https://bottradeforex.com/chart-pro), mã nguồn: `BTF_OrderFlow.pine`.

## Cài vào chart

1. Mở BTF Chart Pro, mở **Script Editor**. Trên máy tính là nút **{ }** ở thanh trên. Trên điện thoại, mở **Indicators**, rồi vào mục script của bạn và bấm **＋ Tạo script mới (Script Editor)**.
2. Xoá hết mã trong editor, dán toàn bộ `BTF_OrderFlow.pine`, lưu và thêm vào chart.
3. Dùng khung M5 hoặc M15 với khung nhỏ 1 phút.

## Thiết lập gần với video nhất

Chuyển sang mã `XAUUSDT` (nguồn Binance Futures), thêm chỉ báo này, rồi mở menu **kiểu nến** và bật **Heatmap sổ lệnh (Order book)**. Heatmap là tính năng có sẵn của BTF, dùng lệnh chờ thật trên Binance, thay cho MBO DOM. Menu đó cũng có **Volume footprint** (Bid x Ask thật từng mức giá).

Giá XAUUSDT lệch vài USD so với XAUUSD của broker, nên không chép nguyên mức giá sang lệnh XAUUSD.

## Các thành phần

| Thành phần | Ý nghĩa |
|---|---|
| Vùng cam / xanh dương | HVN: vùng giá giao dịch nhiều nhất trong 300 nến. Cam là vùng lớn nhất. Nhãn: tổng khối lượng và % mua |
| Bong bóng | Nến có khối lượng và delta lớn bất thường. Xanh là mua, đỏ là bán, số là độ lớn delta, càng to càng bất thường |
| Bong bóng đậm | Hấp thụ: bán mạnh nhưng giá bật lên, hoặc mua mạnh nhưng giá bị đẩy xuống |
| Mũi tên ▲ / ▼ | Hấp thụ xảy ra tại vùng khối lượng cao |
| Thang bên phải | Khối lượng mua / bán đã giao dịch theo từng mức giá |

Có 3 điều kiện cảnh báo: hấp thụ bán, hấp thụ mua, hấp thụ bất kỳ.

## Giới hạn

- Delta là **ước lượng** từ màu nến khung nhỏ. Với vàng và Forex, khối lượng là tick volume, không phải số hợp đồng như trên GC futures.
- Thang bên phải **không phải DOM / MBO**. Nó không cho biết lệnh đang chờ.
- Trên M1, mỗi nến chỉ có một chiều nên delta rất thô.
- Bong bóng và mũi tên chỉ hiện khi nến đã đóng và không vẽ lại. Vùng HVN và thang khối lượng thì cập nhật theo nến mới, nên vùng đang thấy có thể khác vùng tại thời điểm mũi tên cũ xuất hiện.
- Chưa backtest hiệu quả. Đây không phải tín hiệu vào lệnh.
