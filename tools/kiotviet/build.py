import json,re,os,glob
D=os.path.dirname(os.path.abspath(__file__));R=os.path.join(D,'..','..')
from collections import Counter
# scan.tsv: dòng đầu "N\t<ncc0>\t<ncc1>…", sau đó ma|tenKV|YYMMDD|giaVAT|gia|nccIdx|soLan|idx:qty;idx:qty
L=open(D+'/scan.tsv',encoding='utf-8').read().strip('\n').split('\n')
NKV=L[0].split('\t')[1:]
SHORT=['HKD Lưu Tiểu Yến (túi, băng keo, màng co)','Sản xuất bài 368','Ngọc Hân Shop (Group Zalo)','Công ty TNHH Zador (thùng hộp)',
 'Công ty TNHH SX & TM Gutamo','Công ty TNHH MTV Vũ Kiến','Vũ Gia (sửa, bảo trì máy)','Nam Nguyễn','Công ty CP Giấy CP',
 'Công ty TNHH In ấn Thành Danh','Công ty TNHH Giấy in Chợ Lớn','Công ty TNHH MTV Mạnh Tài (giấy, mực, máy in)',
 'CP ĐT SX-XNK Hưng Thịnh (Long Vân – màng cán)','Công ty TNHH An Mộc Lam','HKD Vạn Nguyễn (plastic)','Công ty CP Giấy decal Nam Hưng',
 'Công ty TNHH MTV Mẫn An Phát','NCC Móc khoá Mica','HKD Lâm Quốc Minh (foam)','Sản xuất BLINDBOX']
assert len(SHORT)==len(NKV)==20
LQ=dict(re.findall(r'([^=,][^=]*?)=([\d.]+)(?:,|$)',open(D+'/lq.txt',encoding='utf-8').read().strip()))
FIX={'C300OFS-32,5-1':'Giấy in ofset C300 khổ 32,5 (1 tờ)','C350OFS-32,5-1':'Giấy in ofset C350 khổ 32,5 (1 tờ)',
 'Decal115-P-1':'Hàng bán – Giấy decal 115gsm dành cho máy in (1 tờ)','Decal115-P-50':'Hàng bán – Giấy decal 115gsm dành cho máy in (xấp 50)',
 'Decal115-IN-50':'Hàng in – Giấy decal 115gsm dành cho máy in (xấp 50)'}
TG2={'TDM200280mm-1kg':'Túi 20x28 (1kg)','TDM170230mm-1kg':'Túi 17x23 (1kg)','TDM330430mm-1kg':'Túi 33x43 (1kg)','KAS5790':'Sleeve 57x90 (kg)','KimTuyen-3':'Màng kim tuyến lõi 3inch (mét tới, khổ 0,3–0,32)'}
DVT2={'KimTuyen-3':'Mét','Decal115-P-50':'Xấp 50 tờ','Decal115-IN-50':'Xấp 50 tờ'}
src=[]
for l in L[1:]:
    p=l.split('|')
    if len(p)<8 or '{DEL}' in p[0]: continue
    ma,kv,d,gv,g,ni,cnt,ns=p
    nccs=[]
    for x in ns.split(';'):
        if ':' in x:
            i,q=x.split(':'); q=float(q); nccs.append({'n':SHORT[int(i)],'q':int(q) if q==int(q) else q})
    tot=sum(x['q'] for x in nccs)
    lq=float(LQ[ma]) if ma in LQ else tot
    src.append([ma,FIX.get(ma,kv),'20%s-%s-%s'%(d[:2],d[2:4],d[4:6]),float(gv),float(g),int(ni),int(cnt),nccs,int(lq) if lq==int(lq) else lq])
tg={}
for l in open(D+'/tengon.tsv',encoding='utf-8'):
    p=l.rstrip('\n').split('\t')
    if len(p)<4: continue
    tg[p[0]]={'ten':p[1],'size':p[2],'goTat':[x.strip() for x in p[3].split(',') if x.strip()],'macDinh':len(p)>4 and p[4]=='1'}
UNITS={'xấp':'Xấp','xap':'Xấp','bộ':'Bộ','hộp':'Hộp','kg':'kg','1kg':'kg','tờ':'Tờ','1 tờ':'Tờ','cuộn':'Cuộn','cuốn':'Cuốn','cái':'Cái','cây':'Cây','chiếc':'Chiếc','mét':'Mét','tấm a4':'Tấm A4','xấp 50':'Xấp 50 tờ'}
def unit_and_clean(n):
    dvt=''
    while True:
        m=re.search(r'\s*\(([^()]{1,12})\)\s*$',n)
        if m and m.group(1).strip().lower() in UNITS:
            dvt=dvt or UNITS[m.group(1).strip().lower()]; n=n[:m.start()]
        else: break
    return n.strip(),dvt
def grp(ma,ten):
    if re.match(r'hop\d',ma,re.I): return 'Hộp'
    if re.match(r'tdm',ma,re.I): return 'Túi dán miệng'
    if re.match(r'(tzd|ziphl|niemphong|tuiquaido|tuden|tq-)',ma,re.I): return 'Túi khác'
    if re.match(r'(kas\d|s579)',ma,re.I): return 'Sleeve'
    if re.match(r'(c\d+ofs|decal|gdc|g-)',ma,re.I): return 'Giấy – decal'
    if re.match(r'(mo-|bong-|hcheo|hfull|kimtuyen|cuonmang|mc-cat|bangkeo|chongsoc|plastic)',ma,re.I): return 'Màng – băng keo'
    if re.match(r'(pmica|phh|hh44|foam)',ma,re.I): return 'Phôi – NVL'
    if re.match(r'tp-',ma,re.I): return 'Thành phẩm'
    if re.match(r'(b-|h-|bc-\d|hcnh|hs-|ct\d)',ma,re.I) or ten.upper().startswith('[BTP]'): return 'BTP in ấn'
    if re.match(r'(bộ trò chơi|bài tây)',ten,re.I): return 'Thành phẩm'
    return 'Khác'
def tengon(ma,kv):
    n=re.sub(r'^\[(NVL|THE KAS|SP Bỏ|IN YC|ĐỘC QUYỀN ÁNH DƯƠNG)\]\s*-?\s*','',kv,flags=re.I)
    n=re.sub(r'\s*-\s*THÀNH PHẨM','',n,flags=re.I)
    n,dvt=unit_and_clean(n)
    m=re.match(r'Túi dán miệng (\d+)x(\d+)\s*cm\s*-\s*(\d+g|1kg)',n,re.I)
    if m: n='Túi %sx%s (%s)'%(m.group(1),m.group(2),m.group(3))
    m=re.match(r'Túi zip đỏ (\d+)x(\d+)\s*cm\s*-\s*(\d+g)',n,re.I)
    if m: n='Túi zip đỏ %sx%s (%s)'%(m.group(1),m.group(2),m.group(3))
    m=re.match(r'XẤP (\d+) BỌC BÀI THE KAS (\d+x\d+)mm',n,re.I)
    if m: n='Sleeve %s xấp %s'%(m.group(2),m.group(1))
    m=re.match(r'Hộp đóng hàng (Dẹt )?(\d+x\d+x\d+)',n,re.I)
    if m: n='Hộp '+('dẹt ' if m.group(1) else '')+m.group(2)
    n=re.sub(r'\s{2,}',' ',n).strip(' -')
    return n[:70],dvt
def size_of(t):
    m=re.search(r'(\d+(?:[.,]\d+)?)\s*(?:cm|mm)?\s*[x×*]\s*(\d+(?:[.,]\d+)?)(?:\s*(?:cm|mm)?\s*[x×*]\s*(\d+(?:[.,]\d+)?))?',t)
    return 'x'.join(g for g in m.groups() if g) if m else ''
def cid(m): return re.sub(r'[^a-z0-9._-]','_',m.strip().lower())
num=lambda v:int(v) if v==int(v) else v
out={}
for ma,kv,date,gv,g,ni,cnt,nccs,lq in src:
    t,dvt=tengon(ma,kv)
    t=TG2.get(ma,t); dvt=DVT2.get(ma,dvt)
    d={'ma':ma,'tenKV':kv,'ten':t,'nhom':grp(ma,kv),'dvt':dvt,'gia':num(gv),'giaTruocVat':num(g),'ncc':SHORT[ni],'nccKV':NKV[ni],'nccs':nccs,
       'capNhat':date,'soLan':cnt,'slGanNhat':lq,'nguon':'KiotViet – lần nhập gần nhất (quét năm 2026)','goTat':[],'size':size_of(t)}
    if re.match(r'tdm',ma,re.I):
        m=re.match(r'Túi (\d+)x(\d+)',t)
        if m: d['goTat']=['tdm'+m.group(1)+m.group(2)]
    if ma in tg:
        x=tg[ma]; d['ten']=x['ten']; d['goTat']=x['goTat']; d['size']=x['size'] or d['size']
        if x['macDinh']: d['macDinh']=True
    out[cid(ma)]=d
cat=json.load(open(R+'/data/catalog.json',encoding='utf-8'))
keep=[]
for c in cat:
    k=cid(c['ma'])
    if k not in out:
        x=tg.get(c['ma'],{}); d=dict(c); d['ten']=x.get('ten',c['ten']); d['goTat']=x.get('goTat',[]); d['size']=x.get('size','')
        if x.get('macDinh'): d['macDinh']=True
        d['nccs']=[{'n':c['ncc'],'q':0}] if c.get('ncc') else []
        out[k]=d; keep.append(c['ma'])
json.dump(sorted(out.values(),key=lambda d:(d['nhom'],d['ten'])),open(R+'/data/catalog.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
os.makedirs(D+'/docs',exist_ok=True)
for f in glob.glob(D+'/docs/*.json'): os.remove(f)
for k,d in out.items(): json.dump(d,open(D+'/docs/%s.json'%k,'w',encoding='utf-8'),ensure_ascii=False)
print(len(out),'giữ từ danh mục cũ:',keep)
print(Counter(d['nhom'] for d in out.values()))
print('giá 0:',sum(1 for d in out.values() if not d['gia']),'| không đvt:',[d['ma'] for d in out.values() if not d['dvt']])
