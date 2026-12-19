# Đặt hàng kho 811

App lập đơn mua hàng cho kho bán hàng (Hộ kinh doanh The KAS – kho 811), theo quy trình thu mua bản 15/12/2026.

## Có gì
| File | Là gì |
|---|---|
| `index.html` | App đặt hàng: nhập NCC + dòng hàng (gõ mã, tên hoặc size như `6*6*10`), tự tính tiền, xếp mức duyệt, ô **Việc cần làm ngay** từng bước, tin nhắn mẫu, lưu đơn, đọc ảnh phiếu |
| `quy-trinh-3d.html` | Trang học quy trình: mô hình 3D hai luồng trả trước / công nợ, bảng bước nguyên bản, 17 góp ý, ghi chú |
| `data/catalog.json` | 59 mã thường đặt, giá nhập gần nhất lấy từ KiotViet (phiếu nhập quý 4/2026) |

## Mức duyệt (bước 1)
- Dưới 1 triệu: chỉ PO
- 1 – dưới 2 triệu: khảo sát giá AI + 1 báo giá
- Từ 2 triệu: khảo sát giá AI + 3 báo giá
- Từ 5 triệu: thêm Giám đốc duyệt

## Lưu ý khi chạy ngoài Claude
App được viết để chạy như artifact trên claude.ai. Một số tính năng dùng hạ tầng của Claude:
- **Lưu đơn / danh mục dùng chung** (`db`): mở file ngoài Claude thì chỉ lưu trên trình duyệt (localStorage), danh mục trống – nhập tay hoặc dán từ `data/catalog.json`.
- **Đọc ảnh phiếu** (`sample`): chỉ có khi mở trong Claude.
- **Cài thành ứng dụng** (`desktop`): chỉ có trong app Claude trên máy tính.

Mở trực tiếp `index.html` trên trình duyệt hoặc GitHub Pages vẫn dùng được phần nhập đơn, tính tiền, mức duyệt, các bước và tin nhắn mẫu.

## Bản đang chạy
- App: https://claude.ai/artifact/KxcgyUqQioEmDVezwfrMFP
- Quy trình 3D: https://claude.ai/artifact/RsdYKEmdtuDbC99fU61kiV
