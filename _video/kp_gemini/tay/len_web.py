# -*- coding: utf-8 -*-
"""Biến kịch bản viết tay (bN.txt) thành bài web F0 có bảng, câu tự kiểm tra, nguồn bấm được. python3 len_web.py"""
import sys,json,re,datetime as dt
R='/home/claude/full/r'; sys.path.insert(0,R+'/_video'); import so_chu
from bai_web import BAI
import seo_bai as SB
KHOI={}; LICH=SB.lich(BAI)
for n in range(1,99):
    try: t=open(f'/home/claude/kp/tay/b{n}.txt',encoding='utf-8').read()
    except FileNotFoundError: continue
    for k in re.split(r'(?m)^=',t)[1:]:
        L=[x for x in k.strip().split('\n') if x.strip()]; KHOI[L[0].split('|')[1]]=L[1:]
RIENG="Mỹ|California|Sam|Brannan|San Francisco|Levi Strauss|Jacob Davis|Wells|Fargo|Studebaker|James Marshall|Ford|Henry|Johnny Carson|Michelin|André|Clermont|Pháp|Barbie|Mattel|Lilli|Ruth|Barbara|Tetris|Pajitnov|Alexey|Henk|Rogers|Moscow|Game Boy|Nintendo|Liên Xô|George de Mestral|Velcro|Apollo|Kahneman|Tversky|Đức|Tết|Việt Nam|Xerox|Apple|Luckin|Costco|Theranos|Starbucks|Alto|Trung Quốc|Wall Street Journal|Charles|Ponzi|Blockbuster|Netflix|Lego|Legoland|Hetty|Green|New York|SoftBank|WeWork|Marvel|Disney|Na Uy|eBay|Ty Warner|Fed|NBIM|Boston|Châu Âu|Las Vegas|Yap|Palau|Hà Nội|Amsterdam|Pieter Harmensz|Diderot|Pháp|McDonald's|Concorde|Florida|Monte Carlo|Toyota|IKEA|Tứ Xuyên|Nhật|Northern Rock|Nam Phi|Newton|Nam Hải|Pareto|Cambridge|Roosevelt|Thụy Sĩ|Swatch|Mali|Cairo|Mansa Musa|Al-Umari|Ai Cập|Tây Phi|Ingvar Kamprad|Nauru|Na Uy|London|Leonardo|New Coke|Coca-Cola|Pepsi|Philippines|Tylenol|Chicago|Singer|Panama|Suez|Lesseps|Edward Clark|Úc|Taleb|Calcutta|Ấn Độ|Martinique|Tudor|Harvard|Mumbai|Toys R Us|Jevons|Watt|Bangladesh|Grameen|Yunus|Nobel|Forbes|Trung Hoa|Ba Tư|Constantinople|Justinian|Edison|Tesla|Westinghouse|General Electric|Niagara|Buffalo|Venezuela|Venice|La Mã|Bolivar|McLean|Houston|Ideal X|Nintendo|Kyoto|Southwest|Texas|QWERTY|Sholes|Remington|Dvorak|Aldi|Đức|Karl|Theo|Wells Fargo|Goodhart|Wald|Post-it|Boise|Silver|Fry|Sears|Amazon|Kellogg|Post|Medici|Florence|Rome|Giovanni|Waterloo|Rothschild|Satan|Ando|Momofuku Ando|Osaka|Lloyd|Edward Lloyd|Hershey|Philadelphia|Lancaster|Tupperware|Tupper|Brownie Wise|Wise|Anh".split('|')
def thuong(s):
    if s.isupper() or sum(c.isupper() for c in s)>len(s)*.45:
        s=s[:1]+s[1:].lower()
        for r in RIENG: s=re.sub(r'(?i)(?<!\w)'+r+r'(?!\w)',r,s)
    return re.sub(r'\bnăm 1(\d{3})',r'năm 1\1',s)
def so(s):
    s=so_chu.doi(s).strip()
    # năm viết kiểu 1.720 → 1720 (chỉ khi đứng sau chữ năm/thế kỷ/tháng, hoặc 'từ/tới … ' liền sau một năm)
    s=re.sub(r'(?i)\b(năm|tháng \d+ năm|mùa \w+ năm|đầu năm|cuối năm) ([12])\.(\d{3})(?![\d.])',r'\1 \2\3',s)
    s=re.sub(r'(?i)\b(giai đoạn|tài khóa) ([12])\.(\d{3})(?: tới ([12])\.(\d{3}))?',lambda m:m[1]+' '+m[2]+m[3]+(' tới '+m[4]+m[5] if m[4] else ''),s)
    return s
def doan(s):
    out=[];c=''
    for q in re.split(r'(?<=[.?!])\s+',s):
        if len(c)+len(q)>300 and c: out.append(c); c=q
        else: c=(c+' '+q).strip()
    return out+[c] if c else out
LK=[('hàng tồn kho','hang-ton-kho-la-gi'),('hàng tồn','hang-ton-kho-la-gi'),('khoản khách nợ','khoan-phai-thu-khach-hang-la-gi'),('nợ phải thu','khoan-phai-thu-khach-hang-la-gi'),('quỹ dự phòng','quy-du-phong-truoc-khi-dau-tu'),('lạm phát','lam-phat-va-chung-khoan'),('lãi kép','lai-kep-trong-dau-tu'),('bong bóng','bong-bong-tai-san-la-gi'),('báo cáo tài chính','cach-doc-bao-cao-tai-chinh'),('mất giá','khau-hao-la-gi'),('nợ xấu','no-xau-ngan-hang-la-gi'),('bảo hiểm tiền gửi','trai-phieu-ngan-hang-co-duoc-bao-hiem-tien-gui'),('trái phiếu','trai-phieu-la-gi'),('cổ tức','co-tuc-la-gi'),('hủy niêm yết','co-phieu-bi-huy-niem-yet-la-gi'),('lợi thế','loi-the-canh-tranh-moat'),('đám đông','hieu-ung-bay-dan-la-gi'),('thanh khoản','thanh-khoan-co-phieu-la-gi')]
CHI={'mất giá':{'nuoi-o-to'},'lợi thế':{'lua-552','velcro-1941','container-1956','swatch-1983','costco-hot-dog','aldi-1946'}}
def noi(B,b):
    # tối đa 4 liên kết trong bài, mỗi trang đích 1 lần, chỉ trong đoạn văn
    n=0; da={b['slug']}|set(b['rel'])
    for cum,sl in LK:
        if n>=4: break
        if sl in da or (cum in CHI and b['nguon'] not in CHI[cum]): continue
        for x in B:
            if x[0]=='p' and '<a ' not in x[1]:
                m=re.search(r'(?i)(?<!\w)'+cum+r'(?!\w)',x[1])
                if m: x[1]=x[1][:m.start()]+f'<a href="/f0/{sl}.html">{m.group()}</a>'+x[1][m.end():]; da.add(sl); n+=1; break
    return n
def bai(b):
    b=dict(b); b.update({'mo':LICH[b['nguon']]} if b['nguon'] in LICH else {}); b=dict(b,**SB.SUA.get(b['nguon'],{})); b['grp']=SB.nhom(b['nguon']); co=[q for q,_ in b['faq']]
    b['faq']=[list(x) for x in b['faq']]+[list(x) for x in SB.HOI.get(b['nguon'],[]) if x[0] not in co]
    B=[]; lien=0
    def p(s):
        for x in doan(so(s)): B.append(["p",x])
    for x in KHOI[b['nguon']]:
        if x[0]=='#':
            h=b['h2'].get(x[1:].strip(),x[1:].strip())
            if h!='Mở đầu': B.append(["h2",h])
            continue
        c=x.split('|'); loi=c[-1]
        if c[0]=='E': continue
        if c[0]=='G': p(loi); B.append(["table",[[thuong(c[1]),"Con số" if sum(any(z.isdigit() for z in y.split('=')[1]) for y in c[4].split(';'))*2>=len(c[4].split(';')) else "Chi tiết"]]+[[thuong(a),"<b>%s</b>"%thuong(n)] for a,n in (y.split('=') for y in c[4].split(';'))]])
        elif c[0]=='B': p(loi); B.append(["table",[[c[1].split('·')[0].strip(),"Con số"]]+[[y.rsplit('/',3)[0],"<b>%s</b>"%thuong(y.rsplit('/',3)[3])] for y in c[2].split(';')]])
        elif c[0]=='C':
            p(loi); B.append(["table",[["Bên nào","Chuyện gì xảy ra"]]+[["<b>%s</b>"%thuong(y.split('/')[0]),"<br>".join(y.split('/')[1:])] for y in c[1].split(';')]])
        elif c[0]=='K':
            q=[so(y) for y in re.split(r'(?<=[.?!])\s+',loi)]; B.append(["p",q[0]]); B.append(["ul",q[1:]])
        else: p(loi)
    B.append(["h2","Tự kiểm tra 3 câu"])
    B.append(["html",'<div class="thu">'+''.join(f'<details><summary>{i+1}. {q}</summary><p>{a}</p></details>' for i,(q,a) in enumerate(b['thu']))+'</div>'])
    if not b['link']: B.append(["html",'<div class="src"><b>Nguồn:</b> mọi con số trong bài là ví dụ giả định, em tự tính để dễ hình dung. Mức phí, lãi thật xem trong hợp đồng của mình.</div>'])
    else: B.append(["html",'<div class="src"><b>Nguồn, bấm để tự kiểm:</b> '+' · '.join(f'<a href="{u}" target="_blank" rel="noopener nofollow">{n}</a>' for n,u in b['link'])+'. Phép tính có chữ "ví dụ" là em tự tính để dễ hình dung.</div>'])
    # không quá 3 đoạn liền: đoạn thứ 4 tách bằng câu in đậm ngắn đầu đoạn
    noi(B,b); them={'mo':b['mo']} if b.get('mo') else {}; them['tl']=SB.TL[b['nguon']]
    return dict(slug=b['slug'],kw=b['kw'],grp=b['grp'],date=b.get('mo') or b.get('date','2026-12-23'),**them,title=b['title'],desc=b['desc'],faq=b['faq'],rel=b['rel'],body=B)
if __name__=='__main__':
    p=R+'/_f0/bai.json'; a=json.load(open(p,encoding='utf-8')); S={x['slug'] for x in a}
    for b in BAI:
        x=bai(b); w=sum(len(re.sub('<[^>]+>',' ',json.dumps(y[1],ensure_ascii=False)).split()) for y in x['body'])
        assert len(x['title'])<=65,(x['title'],len(x['title'])); assert 110<=len(x['desc'])<=158,(b['slug'],len(x['desc'])); assert all(r in S or r in [c['slug'] for c in BAI] for r in x['rel']),[r for r in x['rel'] if r not in S]
        a=[y for y in a if y['slug']!=x['slug']]+[x]; print(x['slug'],w,'từ',len(x['body']),'khối')
    json.dump(a,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=0)
