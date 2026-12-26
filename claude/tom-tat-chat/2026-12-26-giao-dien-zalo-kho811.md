# Tóm tắt phiên – app Đặt hàng kho 811 (26/12/2026)

**Lưu lúc:** 26/12/2026 ~21:40 (giờ VN)

## Yêu cầu của anh (nguyên văn)
- "vậy thôi làm tiếp bên này đi. Nối các cộng việc làm sao mà nhhấn là bạn gửi đc tin nhắn, giao diện dễ nhìn hơn thuận tiện hơn, hàng nhập đầy đủ hơn, ... Làm việc đi"
- "bấm tiện ích rồi đó" (đã nối lại Claude in Chrome)

## Anh đã chốt / đã bác
- Gõ tìm giữ cả 3 kiểu: mã / size / gõ tắt.
- Sheet tên gọn 59 mã: anh không sửa gì → coi như duyệt, đã áp vào app.
- Tin nhắn: văn mẫu ngắn gửi Zalo, không dùng email.

## Đã làm / đã phát hành
- App https://claude.ai/artifact/KxcgyUqQioEmDVezwfrMFP, bản 1798295268-61ad:
  - Giao diện mới: tab Lên đơn / Đơn đang chạy / Danh mục mã / Danh bạ Zalo.
  - Ô gõ nhanh nhận "6*6*10 2k"; dán nhiều dòng; đọc ảnh phiếu.
  - Tách đơn theo NCC. Chip "NCC từng giao các mã này".
  - Thẻ "Việc cần làm ngay" có nút "Gửi Zalo – <vai trò>": chép tin + mở zalo.me.
  - Ô "Đọc trả lời" tự đánh dấu xong bước.
- Thêm capability `user` để danh bạ Zalo lưu riêng từng người (`data/users/<uid>/danhba`). Số cũ trong `ui/zalo` được chuyển sang.
- Quét KiotViet, Nhập hàng "Năm nay": 843 phiếu, 126 phiếu có NCC, ra 223 mã (bỏ HH44{DEL}).
  - Mỗi mã có giá nhập gần nhất (có VAT và trước VAT), NCC, các NCC từng giao, số lần nhập, SL lần gần nhất.
- Đã nạp db 200/223 mã (59 mã cũ được ghi đè).
- Repo: thêm `tools/kiotviet/build.py` + `scan.tsv` + `lq.txt` + `tengon.tsv`; cập nhật `data/catalog.json` và CLAUDE.md.

## Đang dở / chờ anh
- 23 mã chưa nạp (TQ-* túi quà, TZD* túi zip đỏ, ZIPHL030): auto mode chặn ghi vì app đang công khai. Chờ anh duyệt.
- Đề xuất tắt chia sẻ công khai: ai có link đọc được đơn, giá, NCC, số Zalo KTT.
- SĐT NCC bị che trên KiotViet → anh nhập ở tab Danh bạ.
- Đơn nháp rỗng mxqbbkd2, mxr18oz8 có thể xoá.
- Đơn Zador đã nhận 24/12 (PN001010, 8.013.600đ).

## Lỗi + bài học
- Hai trình duyệt Chrome cùng nối → lỗi "No group" → chọn Browser 215f.
- Tab nền bị bóp tốc độ → đóng tab phụ.
- Kết quả JS quá 1000 ký tự bị cắt → trả về mảng các mẩu ≤950 ký tự.
- Mã có dấu phẩy (C300OFS-32,5-1) → không tách chuỗi theo dấu phẩy.
- db lồng mảng không chắc được hỗ trợ → `nccs` lưu dạng [{n,q}]; app tự đổi về cặp.
- Khi app public: mọi db_write cần `shared_live:"public"`, và auto mode có thể chặn ghi dữ liệu giá/NCC.

## Khoá phát hành
- Bản app: 1798295268-61ad (trước đó: 1798295256-6e68 khai báo capability; 1797947954-9823 bản 24/12 của phiên khác).
- Repo: hienhn1510/dat-hang-kho-811, nhánh main (commit phiên này: "Giao diện mới, gửi Zalo, 223 mã KiotViet").
