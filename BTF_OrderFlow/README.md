# BTF Order Flow

Chỉ báo Pine cho [BTF Chart Pro](https://bottradeforex.com/chart-pro), mã nguồn: `BTF_OrderFlow.pine`.

## Cài vào chart

1. Mở BTF Chart Pro, mở **Script Editor**. Trên máy tính là nút **{ }** ở thanh trên. Trên điện thoại, bấm nút **⋯** ở thanh dưới, kéo tới mục **Công cụ**, chọn **Script Editor**.
2. Xoá hết mã trong editor, dán toàn bộ `BTF_OrderFlow.pine`, lưu và thêm vào chart.
3. Dùng khung M5 hoặc M15 với khung nhỏ 1 phút.

## Thiết lập gần với video nhất

Chuyển sang mã `XAUUSDT` (nguồn Binance Futures), thêm chỉ báo này, rồi mở menu **kiểu nến** và bật **Heatmap sổ lệnh (Order book)**. Heatmap là tính năng có sẵn của BTF, dùng lệnh chờ thật trên Binance, thay cho MBO DOM. Menu đó cũng có **Volume footprint** (Bid x Ask thật từng mức giá).

Giá XAUUSDT lệch vài USD so với XAUUSD của broker, nên không chép nguyên mức giá sang lệnh XAUUSD.

## Các thành phần

| Thành phần | Ý nghĩa |
|---|---|
| Vùng cam / xanh dương | HVN: vùng giá giao dịch nhiều nhất trong 300 nến. Cam là vùng lớn nhất. Nhãn: tổng khối lượng |
| Khung "GIẰNG CO" | Ít nhất 5 nến đi ngang trong biên độ hẹp. Tự cập nhật tới khi có nến đóng cửa ra ngoài. Dải cam bên trong là mức có khối lượng lớn nhất. "Quét" là râu vượt biên nhưng nến đóng cửa bên trong |
| "Phá lên" / "Phá xuống" | Vùng giằng co gần nhất đã kết thúc và hướng phá |
| Bong bóng (kiểu "Rau nen", mặc định) | Râu nến dài và có khối lượng lớn. Số là khối lượng ở râu. Xanh: râu dưới, giá bị đẩy lên. Đỏ: râu trên, giá bị đẩy xuống. Màu là hướng giá bật, không phải bên chủ động |
| Bong bóng (kiểu "Moi muc gia") | Mức giá trong nến có khối lượng lớn bất thường. Xanh / đỏ khi ước lượng gần như một chiều, xám khi chưa rõ, đậm khi hấp thụ |
| Mũi tên ▲ / ▼ | Bóng ở râu (hoặc hấp thụ) nằm tại vùng khối lượng cao, sau khi nến đóng |
| Thang bên phải | Khối lượng đã giao dịch theo từng mức giá, không tách mua / bán |

Có 5 điều kiện cảnh báo: hấp thụ bán, hấp thụ mua, hấp thụ bất kỳ, phá lên và phá xuống vùng giằng co.

## Giới hạn

- Delta là **ước lượng** từ màu nến khung nhỏ. Với vàng và Forex, khối lượng là tick volume, không phải số hợp đồng như trên GC futures.
- Thang bên phải **không phải DOM / MBO**. Nó không cho biết lệnh đang chờ.
- Trên M1, mỗi nến chỉ có một chiều nên delta rất thô.
- Mã Pine của BTF không đọc được lệnh khớp (`request.footprint` luôn trả về rỗng), nên mọi khối lượng đều chia từ nến 1 phút.
- Không hiện % mua / bán của vùng: so với footprint Binance theo từng đoạn 15-40 phút, tương quan của ước lượng từ nến chỉ 0,04-0,13. Muốn biết bên chủ động, xem Volume footprint.
- Phá vỡ vùng giằng co không tự dự báo hướng: trên 1608 lần phá vỡ M5 (XAU, XAG, BTC, ETH, khoảng 6000 nến mỗi mã), giá đi tiếp thêm một chiều cao vùng trước khi đảo ngược cùng khoảng cách ở 51,6% số lần, chưa tính phí.
- Khối lượng ở râu: đối chiếu footprint Binance trên 97 râu nến M5 của XAU, XAG, BTC, ETH (31/12/2026), ước lượng / thật có trung vị 1,02, khoảng 10-90% là 0,81-1,23. Bên bán chỉ trội ở khoảng một nửa số râu dưới (12/24), nên bóng xanh không có nghĩa là lực bán bị hấp thụ.
- Khối lượng từng mức giá (kiểu "Moi muc gia") kém chính xác hơn. Đối chiếu footprint Binance ngày 31/12/2026 trên XAU, XAG, BTC, ETH (207 bóng, ngưỡng hạ xuống 0,6 để có nhiều mẫu): trung vị sai lệch vài %, từng bóng có thể lệch 20-50%. Màu đúng 26/37 bóng được tô; với ngưỡng mặc định mới có 4 bóng được tô để đối chiếu (đúng 1), quá ít để tin. Muốn biết bên nào chủ động, hãy xem Volume footprint.
- Bóng trên nến đang chạy cập nhật liên tục và có thể đổi hoặc biến mất tới khi nến đóng (tắt được trong cài đặt). Sau khi đóng, số có thể chỉnh nhẹ khi BTF tải lại dữ liệu 1 phút. Mũi tên và cảnh báo chờ nến đóng.
- Bóng và mũi tên chỉ có trên nến còn dữ liệu 1 phút. BTF cấp khoảng 1000 nến 1 phút gần nhất, tức khoảng 200 nến M5 hoặc 66 nến M15. Nến cũ hơn không có bóng. 10 nến đầu của đoạn có dữ liệu cũng không có bóng vì chưa đủ để tính trung bình.
- Vùng HVN và thang khối lượng thì cập nhật theo nến mới, nên vùng đang thấy có thể khác vùng tại thời điểm mũi tên cũ xuất hiện.
- Chưa backtest hiệu quả. Đây không phải tín hiệu vào lệnh.
