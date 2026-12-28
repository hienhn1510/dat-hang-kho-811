"""Danh sách NCC cho app (đọc từ Sheet "Danh sách nhà cung cấp kho 811", PRESS KHO 28/12/2026).
Không lưu nợ / tổng mua. Ra: data/ncc.json (bản sao doc riêng data/users/<uid>/ncc) và /home/claude/items2/danhba_merge.json."""
import json, os, re, unicodedata
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, '..', '..')
# (mã, tên PRESS/KiotViet, nguồn, SĐT trên sheet, sheet ghi "số tạm", ghi chú sheet, tên gọn trong app)
ROWS = [
 ('NCCP000001','CÔNG TY TNHH VĂN PHÒNG PHẨM NGA','PRESS','',0,'','Công ty TNHH VPP Nga'),
 ('NCCP000002','CÔNG TY TNHH TOP BOARDGAME','PRESS','',0,'Có thể trùng với TBG','Công ty TNHH Top Boardgame (PRESS)'),
 ('NCCP000003','CÔNG TY CỔ PHẦN NGHIÊN CỨU VÀ PHÁT TRIỂN CỘNG ĐỒNG NGÂN TÍN','PRESS','',0,'','Công ty CP NC & PT Cộng đồng Ngân Tín'),
 ('NCCP000004','CÔNG TY TNHH TRƯỜNG PHÁT HƯNG THỊNH','PRESS','',0,'','Công ty TNHH Trường Phát Hưng Thịnh'),
 ('NCCP000005','CÔNG TY TNHH THƯƠNG MẠI VŨ TRÍ','PRESS','',0,'','Công ty TNHH TM Vũ Trí'),
 ('NCCP000006','CÔNG TY TNHH SẢN XUẤT THƯƠNG MẠI KHẢI THUẬN THÀNH','PRESS','',0,'','Công ty TNHH SX TM Khải Thuận Thành'),
 ('NCCP000007','CÔNG TY CỔ PHẦN AN ĐÔNG KIM','PRESS','',0,'','Công ty CP An Đông Kim'),
 ('DALAS','CÔNG TY CỔ PHẦN DALAS VIỆT NAM','KiotViet','0373282280',0,'','Công ty CP Dalas Việt Nam'),
 ('NCC000011','CÔNG TY CỔ PHẦN GIẤY CP','KiotViet','02822266888',0,'','Công ty CP Giấy CP'),
 ('GIAY_NH','CÔNG TY CỔ PHẦN GIẤY DECAL NAM HƯNG','KiotViet','0936589494',0,'','Công ty CP Giấy decal Nam Hưng'),
 ('LV','CÔNG TY CP ĐẦU TƯ SX - XNK HƯNG THỊNH (Long Vân - Màng cán)','KiotViet','1111111111',1,'','CP ĐT SX-XNK Hưng Thịnh (Long Vân – màng cán)'),
 ('NCC000008','Công ty TNHH An Mộc Lam','KiotViet','038 287 3192',0,'','Công ty TNHH An Mộc Lam'),
 ('BT','Công ty TNHH Bao bì Bảo Tiên - Sleeve','KiotViet','000000000',1,'','Công ty TNHH Bao bì Bảo Tiên (sleeve)'),
 ('NCC000006','CÔNG TY TNHH GIÁ KỆ MHBROTHERS','KiotViet','0888464786',0,'','Công ty TNHH Giá kệ MHBrothers'),
 ('NCC000010','CÔNG TY TNHH GIẤY IN CHỢ LỚN','KiotViet','0981500200',0,'','Công ty TNHH Giấy in Chợ Lớn'),
 ('TD','CÔNG TY TNHH IN ẤN THÀNH DANH','KiotViet','0888887386',0,'','Công ty TNHH In ấn Thành Danh'),
 ('MẪN AN PHÁT','CÔNG TY TNHH MỘT THÀNH VIÊN SẢN XUẤT THƯƠNG MẠI DỊCH VỤ MẪN AN PHÁT','KiotViet','0931662139',0,'','Công ty TNHH MTV Mẫn An Phát'),
 ('MT','Công ty TNHH MTV DV TM Mạnh Tài - Giấy, Mực, Máy In','KiotViet','0000000000',1,'','Công ty TNHH MTV Mạnh Tài (giấy, mực, máy in)'),
 ('NCC000012','CÔNG TY TNHH MTV VŨ KIẾN','KiotViet','02862769163',0,'','Công ty TNHH MTV Vũ Kiến'),
 ('NCC000007','Công ty TNHH Sản phẩm Thủ công mỹ nghệ Lixu, TP. Taizhou','KiotViet','0999999999',1,'','Lixu – thủ công mỹ nghệ (Taizhou)'),
 ('ĐỨC TƯỜNG','CÔNG TY TNHH SẢN XUẤT ỐNG GIẤY ĐỨC TƯỜNG','KiotViet','0824504056',0,'','Công ty TNHH SX Ống giấy Đức Tường'),
 ('NCC000004','CÔNG TY TNHH SẢN XUẤT VÀ THƯƠNG MẠI GUTAMO','KiotViet','123',1,'','Công ty TNHH SX & TM Gutamo'),
 ('SH','CÔNG TY TNHH SONG HY -Mực in','KiotViet','000000000000',1,'','Công ty TNHH Song Hy (mực in)'),
 ('TBG','Công Ty TNHH TopBoardGame','KiotViet','0337914236',0,'Có thể trùng với NCCP000002','Công ty TNHH TopBoardGame (KiotViet)'),
 ('ZD','Công ty TNHH ZADOR - THÙNG HỘP','KiotViet','0000000',1,'','Công ty TNHH Zador (thùng hộp)'),
 ('FAM','HKD LÂM QUỐC MINH - Foam','KiotViet','111111111111',1,'','HKD Lâm Quốc Minh (foam)'),
 ('LTY','HKD LƯU TIỂU YẾN - TÚI, BĂNG KEO, MÀNG CO','KiotViet','0916680819',0,'','HKD Lưu Tiểu Yến (túi, băng keo, màng co)'),
 ('VN','HKD TRUNG TÂM TMDV VẠN NGUYỄN (Plastic)','KiotViet','1111111',1,'','HKD Vạn Nguyễn (plastic)'),
 ('NCC000009','Nam Nguyễn','KiotViet','0317792499',0,'','Nam Nguyễn'),
 ('NCC000005','NCC Móc khoá Mica','KiotViet','0123456788',1,'','NCC Móc khoá Mica'),
 ('NCC000002','Ngọc Hân Shop (Group Zalo)','KiotViet','0123456789',1,'','Ngọc Hân Shop (Group Zalo)'),
 ('NCC000003','SẢN XUẤT BÀI 368','KiotViet','012345678',1,'','Sản xuất bài 368'),
 ('NCC000001','Sản xuất BLINDBOX','KiotViet','0382368625',0,'','Sản xuất BLINDBOX'),
 ('VG','Vũ Gia - Sửa bảo trì máy','KiotViet','2222222',1,'','Vũ Gia (sửa, bảo trì máy)'),
]
def norm(s):  # giống norm() trong index.html
    s = unicodedata.normalize('NFD', str(s or '').lower())
    s = re.sub('[\u0300-\u036f]', '', s).replace('đ', 'd')
    s = re.sub('[*×]', 'x', s); return re.sub(r'\s+', ' ', s).strip()
def nk(n): return 'ncc:' + re.sub('[^a-z0-9]+', '-', norm(n))[:60]
MOBILE = re.compile(r'^0(3[2-9]|5[2689]|7[06-9]|8[1-9]|9\d)\d{7}$')
out, zl = [], {}
for ma, kv, ng, sdt, tam, gc, ten in ROWS:
    d = re.sub(r'\D', '', sdt); note = [gc] if gc else []
    if tam: d = ''; note.append('SĐT trên PRESS là số tạm')
    elif d and d.startswith('02'): note.append('Số bàn – không mở Zalo được')
    elif d and not MOBILE.match(d): note.append('SĐT không giống số di động – cần kiểm')
    z = bool(d and MOBILE.match(d))
    out.append({'ma': ma, 'ten': ten, 'kv': kv, 'nguon': ng, 'sdt': d, 'zalo': z, 'ghiChu': ' · '.join(note)})
    if z: zl[nk(ten)] = d
assert len(out) == 34 and len({x['ten'] for x in out}) == 34 and len({nk(x['ten']) for x in out}) == 34
doc = {'list': out, 'capNhat': '2026-12-28', 'nguon': 'Sheet "Danh sách nhà cung cấp kho 811" (PRESS KHO, đọc 28/12/2026)'}
json.dump(doc, open(os.path.join(R, 'data', 'ncc.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
os.makedirs('/home/claude/items2', exist_ok=True)
json.dump({'map': zl}, open('/home/claude/items2/danhba_merge.json', 'w', encoding='utf-8'), ensure_ascii=False)
json.dump(doc, open('/home/claude/items2/ncc_doc.json', 'w', encoding='utf-8'), ensure_ascii=False)
print(len(out), 'NCC; có Zalo:', len(zl)); print(zl)
