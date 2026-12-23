# -*- coding: utf-8 -*-
"""QL1 23/12: đẩy từ khóa cho video kênh phụ viết tay: dòng đầu mô tả = câu trả lời có từ khóa, link thẳng bài web, thẻ lấy từ gợi ý tìm thật, hashtag. python3 seo_video.py"""
import json,glob,re,sys
sys.path.insert(0,'/home/claude/kp/tay'); from bai_web import BAI; import seo_bai as S
R='/home/claude/full/r/_video/'; GY=json.load(open('/home/claude/kp/tay/goiy.json'))
W={b['nguon']:dict(b,**S.SUA.get(b['nguon'],{})) for b in BAI}; LICH=S.lich(BAI); GOC={b['nguon']:b['kw'] for b in BAI}
XAU=re.compile(r'truyện|manga|chap|đam mỹ|book|school|job|net worth|movie|wallpaper|for sale|pdf|minecraft|sách|excel|beer|rượu|roblox|manga|shirt|hotel|penguin|mountain|wolf|voz|có mấy',re.I)
TT={}
for l in open('/home/claude/kp/tay/ten_moi.tsv',encoding='utf-8') if __import__('os').path.exists('/home/claude/kp/tay/ten_moi.tsv') else []:
    a,b=l.rstrip('\n').split('\t'); TT[a]=b
BM=dict(l.rstrip('\n').split('\t') for l in open('/home/claude/kp/tay/bia_moi.tsv',encoding='utf-8') if '\t' in l)
n=0; thieu=[]
for f in sorted(glob.glob(R+'queue/*_tay/meta.json')):
    M=json.load(open(f,encoding='utf-8'))
    for k,m in M.items():
        ng=m['nguon_kenh_chinh'].split(':',1)[1]; ten=m['seri'].split('– ')[-1]; t=[x for x in m['tags'] if x not in('người mới',)]
        if k in BM: m['bia_hook']=BM[k].split('|')
        if ng in TT: m['title']=m['tieu_de']=TT[ng]
        if ng in W:
            b=W[ng]; mo=LICH.get(ng,''); url='https://chungkhoanhuynguyen.com/f0/%s.html'%b['slug'] if mo<=m['ngay'] else 'https://chungkhoanhuynguyen.com'
            dau=re.sub('<[^>]+>','',S.TL[ng]); g=GY.get(GOC[ng],{}); gy=[x for x in dict.fromkeys(g.get('gg',[])+g.get('yt',[])) if not XAU.search(x) and len(x)<40 and ' la gì' not in x and ' điện' not in x.replace('dòng điện','') and x.split()[0].lower() in ' '.join([b['kw'],GOC[ng]]).lower()][:5]
            goc=m.get('mo_ta_goc') or m['mo_ta'].split('\n\n📖')[0]; m['mo_ta_goc']=goc
            nguon=re.search(r'Nguồn: .*$',goc); than=goc[:nguon.start()].strip() if nguon else goc
            ht=' '.join('#'+re.sub(r'\W','',''.join(w.capitalize() if not w.isupper() else w for w in x.split())) for x in ([b['kw']] if len(b['kw'])<28 else [])+['tài chính cá nhân' if S.nhom(ng)==9 else 'câu chuyện kinh doanh' if S.nhom(ng)==10 else 'tâm lý đầu tư' if S.nhom(ng)==5 else 'kinh tế','chứng khoán huy nguyễn'])
            m['mo_ta']=f"{dau}\n\n{than}\n\n📖 Bài đọc đầy đủ, có nguồn: {url}\n🌐 Bảng giá, báo cáo tài chính miễn phí: https://chungkhoanhuynguyen.com\n💬 Zalo: 0365.188.286\n\n{nguon.group() if nguon else ''}\n{ht}"; m['link_web']=url
            t=[b['kw'],GOC[ng]]+gy+t
            w=set(re.findall(r'\w+',b['kw'].lower()))-{'là','gì','ai','nào','sao','vì','tại','thế','nên','năm'}
            if len(w&set(re.findall(r'\w+',m['title'].lower())))<len(w)*.6: thieu.append((ng,b['kw'],m['title']))
        L=[]; [L.append(x) for x in t+[ten,'Chứng Khoán Huy Nguyễn'] if x.lower() not in [y.lower() for y in L]]
        while sum(len(x)+2 for x in L)>440: L.pop(-3)
        m['tags']=L[:14]; n+=1
    json.dump(M,open(f,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(n,'video'); [print(*x,sep=' | ') for x in thieu]
