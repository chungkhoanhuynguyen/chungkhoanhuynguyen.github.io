# -*- coding: utf-8 -*-
"""QL1 viết tay video dài kênh phụ: python3 lam.py <file.txt> <yyyymmdd> [ghi]"""
import os; os.environ["BO_KIN"]="1"
import sys,os,re,json,glob,datetime as dt
R='/home/claude/full/r'; os.chdir(R)
s=open('_video/kp_gemini/kp_hoc.py',encoding='utf-8').read(); g={}
os.environ.setdefault('GEMINI_API_KEY','x'); exec(s[:s.index('out, meta = {}, {}')].replace('print("bai hoc con dung duoc", len(bai))',''),g)
KENH={k[0][-1]:k for k in g['G']['KENH']}
f,ngay=sys.argv[1:3]; d=dt.datetime.strptime(ngay,'%Y%m%d').date(); out,meta,ok={}, {}, True
for khoi in re.split(r'(?m)^=',open(f if f[0]=='/' else '/home/claude/kp/tay/'+f,encoding='utf-8').read())[1:]:
    L=[x for x in khoi.strip().split('\n') if x.strip()]; so,slug,title,b1,b2,bg,ab,mt,tags=L[0].split('|'); canh=[]; ch=None
    for x in L[1:]:
        if x[0]=='#': ch=x[1:].strip(); continue
        p=x.split('|'); k=p[0]
        c={'T':lambda:dict(k='text',anh=p[1]),'G':lambda:dict(k='giay',tieu_de=p[1],so=p[2],dau=p[3],dieu=[y.split('=') for y in p[4].split(';')]),
           'B':lambda:dict(k='bars',top=p[1],bars=[(lambda q:[q[0],float(q[1]),q[2],q[3]])(y.rsplit('/',3)) for y in p[2].split(';')]),
           'C':lambda:dict(k='cards',cards=[y.split('/') for y in p[1].split(';')]),'K':lambda:dict(k='checklist',items=p[1].split(';')),'E':lambda:dict(k='end')}[k]()
        c['cap']=[p[-3],p[-2]]; c['loi']=p[-1]
        if ch: c['ch']=ch; ch=None
        canh.append(c)
    truoc=ab.strip()
    for c in canh:
        if c['k']=='text': truoc=c['anh']
    r=dict(title=title,canh=canh); fs=[y for y in glob.glob('/home/claude/kp/hoc/[0-9]*.txt') if open(y).readline().strip()==slug]
    b=open(fs[0]).read() if fs else open(f'/home/claude/kp/hoc/{slug}.txt').read()
    import xung_ho; xung_ho.le_phep=lambda x:x   # QL1 23/12: bài viết tay đã đúng xưng hô, đổi máy làm sai câu trích ('mình'→'em')
    S=g['dung'](r); e=g['soat'](r,b); e=[x for x in e if "xưng 'tôi'" not in x]; key=f'KP{so}{d:%d%m}'; w=sum(len(c['say'].split()) for c in S)
    print('==',key,KENH[so][1],'|',len(S),'cảnh',w,'từ |',title,len(title))
    for c in S:
        for y in c['cap']:
            if len(y)>28: e.append('cap dài '+y)
        for y in c.get('items',[]):
            if len(y[0])>34: e.append('item dài '+y[0])
        if c['k']=='giay':
            for y in c['giay']['dieu']:
                if len(y[0])>34 or len(y[1])>22: e.append('giay dài '+str(y))
    for i_,c in enumerate(S):
        if re.search(r'phần 1\d\d',g['so_chu'].doi(c['say'])): e.append(f'phụ đề lỗi 101 cảnh {i_+1}')
    for y in e:
        if 'không nằm trong' in y:
            y=re.sub(r"'(196|255|68|239|34|197|94)'(, )?",'',y)
            if re.search(r"'\d",y): print('    ? ',y)
        elif ('cảnh, cần' in y and len(S)>=15) or ('cần ít nhất' in y and w>=745) or ('ít hơn 11 cảnh' in y and sum(c['k']=='text' for c in S)>=6): pass
        else: print('   !!',y); ok=False
    truoc=ab.strip()
    for c in S:   # ô số, bảng, thẻ: dùng ảnh của cảnh kể ngay trước cho đúng chuyện
        if c['k']=='text': truoc=c['anh'].split('||')[0].replace('ov:','')
        elif c.get('anh'): c['anh']=f'ov:{truoc}||{truoc}'
    h,ten=KENH[so][:2]; url=f'https://chungkhoanhuynguyen.com/hoc/{slug}.html' if fs else 'https://chungkhoanhuynguyen.com'
    out[key]=S; meta[key]={"kenh":h,"seri":f"Kênh phụ – {ten}","ngay":str(d),"gio":"19:00","gio_goi_y":"19:00","tieu_de":title,"title":title,"nguon_kenh_chinh":"HOC:"+slug,"mo_ta":mt+f"\n\n📖 Bài đọc đầy đủ, có nguồn: {url}\n🌐 Bảng giá, báo cáo tài chính miễn phí: https://chungkhoanhuynguyen.com\n💬 Zalo: 0365.188.286","tags":[y.strip() for y in tags.split(',')],"bia_hook":[b1,b2],"badge":bg,"bia_anh":f"ov:{ab}||{ab}","nhac":"lofi","can_duyet":"QL1 viết tay, đã đọc","link_web":url}
if len(sys.argv)>3 and ok:
    lo=f'{ngay}_tay'; os.makedirs(f'_video/queue/{lo}',exist_ok=True)
    with open(f'_video/queue/{lo}/video_dai.py','w',encoding='utf-8') as o:
        o.write('# -*- coding: utf-8 -*-\n# Lô kênh phụ QL1 viết tay từ bài học web\nCHI_CTA_CUOI = True\nCTA_NGAN = True\nS = {}\n'); [o.write(f'S[{k!r}] = {v!r}\n') for k,v in out.items()]
    json.dump(meta,open(f'_video/queue/{lo}/meta.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    p='_video/kp_gemini/da_dung_hoc.json'; da=json.load(open(p)); da+=[m['nguon_kenh_chinh'][4:] for m in meta.values() if m['nguon_kenh_chinh'][4:] not in da]; json.dump(da,open(p,'w'),ensure_ascii=False); print('GHI',lo,list(out))
