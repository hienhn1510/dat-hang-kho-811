# Dự án: Đặt hàng & quy trình thu mua kho 811 (The KAS)

Người dùng: anh Hiển (kho bán hàng). Trả lời tiếng Việt, ngắn, gọi "anh", xưng "em".

## Việc thường làm
- **"lên đơn …"** (mã/size + số lượng + NCC): tra `data/catalog.json` hoặc db `items/*`, ghi đơn vào db `orders/<id>` rồi set `ui/mo` = `{id, at}` để app tự mở đơn vào form. Báo: bảng mã–SL–giá–thành tiền, tổng, mức duyệt, bước tiếp theo, thứ còn thiếu (hạn TT…).
- **"cập nhật giá mã thường đặt"**: vào KiotViet (Chrome của anh, thekas.kiotviet.vn → Mua hàng → Nhập hàng, lọc thời gian), mở từng phiếu có NCC, lấy giá nhập lần gần nhất (cột "Giá nhập có VAT"), ghi đè `items/*`.
- Tra mã KiotViet → luôn kèm nhà cung cấp của mã.

## Quy trình thu mua (bản 15/12/2026)
- Ngưỡng: <1tr chỉ PO · 1–<2tr khảo sát AI + 1 báo giá · ≥2tr khảo sát AI + 3 báo giá · ≥5tr thêm Giám đốc (anh Hải) duyệt. App tính trên tổng đã gồm thuế.
- Trả trước: B0 NCC → B1 báo giá → B2 PO → B3 duyệt → B4 chuyển tiền (KT làm QR, nội dung = mã PO, Chủ HKD chuyển 11–14h) → B5 PRESS gắn ảnh CK → B6 nhận hàng → nhập tồn KiotViet → B7 đối chiếu.
- Công nợ: B0–B3 → B6 → nhập tồn → B7 → B8 anh Đoài theo dõi hạn → B4+B5.
- **Chưa chốt** (câu 3–8): ai duyệt PO, ai nhận hàng 811, hàng thiếu, đơn gấp, trước/sau thuế, chứng từ. Ghi "chưa chốt", không tự điền tên.
- Người: anh Đoài = kế toán trưởng chi nhánh trung tâm; chị Loan = kế toán kho tổng.

## Quy ước mã
- Hộp theo size, số thứ tự tuỳ ý: 10x6x6=Hop005, 15x10x5=Hop009, 20x12x8=Hop001, 12x12x6=Hop007, 8x8x12=Hop006, 25x18x3=Hop002, 35x25x3=Hop003, 34x29x5=Hop004 (NCC Zador).
- Túi dán miệng: "9x16" → TDM90160mm-100g (mặc định 100g); tdm30 = TDM300420mm-100g (NCC Lưu Tiểu Yến).
- Sleeve: KAS6590-100pKD, KAS5790-100pKD… (có hậu tố pKD).

## File & artifact
| Thứ | Ở đâu |
|---|---|
| App đặt hàng | `index.html` = artifact https://claude.ai/artifact/KxcgyUqQioEmDVezwfrMFP (slug 998865c1-6ece-4bbb-b5f5-99b71dcfe09a). Capabilities: db, desktop, sample(images), user. Đang **public** → mọi lần publish kèm `shared_live:"public"` + `artifact_title:"Đặt hàng kho 811"`. |
| Trang quy trình 3D | `quy-trinh-3d.html` = https://claude.ai/artifact/RsdYKEmdtuDbC99fU61kiV |
| Sheet tên gọn 59 mã (đã áp vào app 26/12) | https://claude.ai/artifact/XvnhFyUj1MFSQ5pthoEmde |
| Danh mục mã | `data/catalog.json` (bản sao db `items/*`, 223 mã quét KiotViet năm 2026). Dựng lại: `python3 tools/kiotviet/build.py` (đọc `scan.tsv`, `lq.txt`, `tengon.tsv`) |
| Danh sách 34 NCC (mã PRESS/KiotViet, tên gọn, SĐT; không có nợ) | `data/ncc.json` = doc riêng `data/users/<uid>/ncc` (dựng: `python3 tools/ncc/build_ncc.py`). Nguồn: Sheet https://claude.ai/artifact/EfUXQaE2U1mY1Fm53nsyED |
| Tóm tắt các phiên | `claude/tom-tat-chat/` |

db: `orders/<id>` {id, created, day, ng, po, ncc, han, loai: pre|deb, moi, gap, le, vi, vat, items[{ma,ten,sl,dvt,gia,ncc}], done{}} · `items/<cid(mã)>` {ma, tenKV, ten (tên gọn), nhom, dvt, gia (có VAT), giaTruocVat, ncc, nccKV, nccs[{n,q}], capNhat, soLan, slGanNhat, goTat[], size, macDinh?, nguon} · `ui/mo` {id, at} · `ui/zalo` (cũ, app chỉ đọc để chuyển số sang danh bạ) · `data/users/<uid>/danhba` {map} (danh bạ Zalo riêng từng người: vai trò ketoan/kttruong/quanly/giamdoc/chuhkd/doai/loan/nhanhang, NCC = 'ncc:'+slug).

Giao diện (26/12): tab Lên đơn / Đơn đang chạy / Danh mục mã / Danh bạ Zalo. "Gửi Zalo" = chép tin vào bộ nhớ + mở zalo.me/<sđt> (anh Ctrl+V, Enter). Không có connector Zalo.

## Quy tắc
- Sửa `index.html` ở repo → publish lên artifact (patch) → commit + push. Giữ hai nơi giống nhau.
- Bảng mới: Claude Sheet. Tin nhắn: văn mẫu ngắn (Zalo), không email.
- KiotViet/sàn: chỉ đọc; phiếu nhập chỉ **Lưu tạm**, không Hoàn thành; hỏi trước mọi thao tác đổi dữ liệu.
- Mỗi ~20 tin hoặc sau phát hành: ghi tóm tắt vào `claude/tom-tat-chat/`.

## Đang dở
- 23 mã (túi quà TQ-*, túi zip đỏ TZD*, ZIPHL030) chưa nạp db: auto mode chặn vì app đang công khai. Chờ anh duyệt / tắt công khai.
- App public → ai có link (đăng nhập) đọc được đơn, giá, NCC, số Zalo KTT trong `ui/zalo`. Đã đề xuất tắt chia sẻ.
- Đã nạp 11 số Zalo NCC (di động thật) vào danh bạ riêng. 23 NCC còn lại chưa có Zalo (13 số tạm, 2 số bàn, 1 số lạ 0317…, 7 NCC PRESS không có số), trong đó có Zador, Gutamo, Bài 368 → anh nhập ở tab Danh bạ.
- Đề xuất chờ chọn: quy cách thùng · mức tồn tối thiểu.
- Đơn Zador đã nhận 24/12 (PN001010, 8.013.600đ). Đơn nháp rỗng mxqbbkd2, mxr18oz8 có thể xoá. `dayquaitui-Do` giá 0 cần kiểm.
