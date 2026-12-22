# khuôn viết nhanh video dài 3D kênh chính (QL1 22/12/2026)
import copy,json,os
V=(255,196,0);D=(239,68,68);X=(34,197,94);T=(255,255,255)
CAM={'cafevh':([[-27.4,1.5,2.3],[-27.7,0.8,5.2],42],[[-27.6,1.42,3.0],[-27.7,0.8,5.2],38]),
'phongkhach':([[1.0,1.3,2.6],[1.0,0.9,-1.8],38],[[1.0,1.25,2.0],[1.0,0.9,-1.8],33]),
'nganhang':([[0.5,1.55,4.0],[0.0,1.1,-1.5],42],[[0.4,1.5,3.3],[0.0,1.1,-1.5],38]),
'vanphong':([[0.9,1.5,4.4],[0.3,1.3,-1.0],44],[[0.6,1.45,3.4],[0.2,1.35,-1.2],39])}
class Bai:
    def __init__(s): s.S=[];s.n=0;s.c=None
    def ch(s,t): s.c=t
    def _(s,o,cap,say,m=V,moc=True):
        o['cap']=cap;o['cols']=(T,m);say=[say] if isinstance(say,str) else say
        for i,x in enumerate(say):
            q=copy.deepcopy(o);q['say']=x
            if q['k']=='3d':
                a,b=CAM[q['set']];s.n+=1;a,b=(a,b) if s.n%2 else (b,a);q['cam']={'from':a,'to':b}
            elif i==0 and moc: q['moc']=True
            if q['k']=='noti' and i: q['noti']['co_san']=len(q['noti']['items'])
            if s.c: q['ch']=s.c;s.c=None
            s.S.append(q)
    def d(s,st,lb,a,b,cap,say,ea='smile',eb='worried',aa='noi',ab='noi'):
        if st in('cafevh','phongkhach'):
            p=[(-28.25,0.15,5.2),(-27.15,0.15,5.2)] if st=='cafevh' else [(0.35,0,-1.85),(1.65,0,-1.85)]
            cast=[dict(a=a,p=list(p[0]),act=aa,expr=ea,ngoi=True),dict(a=b,p=list(p[1]),act=ab,expr=eb,ngoi=True)]
        elif st=='nganhang': cast=[dict(a='nv',p=[0,0,-2.3],act='noi'),dict(a=a,p=[0,0,0.6],act=aa,expr=ea)]+([dict(a=b,p=[0.8,0,0.6],act=ab,expr=eb,side=-1)] if b else [])
        else: cast=[dict(a='huy',p=[-0.7,0,0.5],act='chitay',expr='smile',side=-1),dict(a=b,p=[0.9,0,0.7],act='noi',expr=eb,side=-1)]
        s._({'k':'3d','set':st,'light':'day','label':lb,'cast':cast},cap,say)
    def noti(s,g,n,it,cap,say,m=D): s._({'k':'noti','noti':{'gio':g,'ngay':n,'items':it}},cap,say,m)
    def giay(s,t,so,dau,dieu,cap,say,m=D): s._({'k':'giay','giay':{'tieu_de':t,'so':so,'dau':dau,'dieu':dieu}},cap,say,m)
    def so(s,anh,v,f,u,top,sub,cap,say,m=D): s._({'k':'bignum','short':True,'anh':anh,'value':v,'fmt':f,'unit':u,'top':top,'sub':sub,'col':m},cap,say,m)
    def cot(s,anh,top,bars,cap,say,m=D): s._({'k':'bars','anh':anh,'top':top,'bars':bars},cap,say,m)
    def ds(s,it,cap,say,m=V,anh='ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'): s._({'k':'checklist','anh':anh,'items':[x if isinstance(x,tuple) else (x,V) for x in it]},cap,say,m)
    def the(s,cs,cap,say,anh='ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'): s._({'k':'cards','anh':anh,'cards':cs},cap,say)
    def chat(s,ten,gio,ms,cap,say): s._({'k':'chat','chat':{'ten':ten,'tv':'Hoạt động 5 phút trước','gio':gio,'mau':X,'msgs':ms}},cap,say)
    def goi(s,ten,loi,cap,say): s._({'k':'call','call':{'ten':ten,'phu':'Đang gọi','mau':X,'loi':loi}},cap,say)
    def het(s,cap,say): s._({'k':'end'},cap,say,moc=False)
def ghi(lo,key,b,title,mt,nguon,tags,anh,bia,bg,b2,bg2,b3,bg3,reel,kt):
    ch=[c['ch'] for c in b.S if c.get('ch')]
    d=mt+' Các nhân vật và số tiền trong truyện là ví dụ giả định. Video không gợi ý mua bán.\n\nNguồn số liệu:\n'+'\n'.join('• '+x for x in nguon)+'\n\nLãi suất, tỷ giá, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\nCần trao đổi riêng: Zalo 0365.188.286'
    M={key:dict(kenh='@chungkhoanhuynguyen',seri='Bài học tiền bạc',ngay='',gio_goi_y='',gio='',nhac='lofi',can_duyet='Kho dự phòng – chưa hẹn',du_phong='KHO DỰ PHÒNG (không hẹn giờ). Trước khi đăng kiểm: '+kt,tieu_de=title,title=title,mo_ta=d,tags=tags,bia_hook=bia,badge=bg,bia_anh=anh,bia_hook_b=b2,badge_b=bg2,bia_hook_c=b3,badge_c=bg3,reel_hook=reel,fb_post=mt+'\n🎬 Xem đầy đủ: {LINK}',chuong=ch)}
    q=f'/home/claude/full/r/_video/queue/{lo}';os.makedirs(q,exist_ok=True)
    open(q+'/video_dai.py','w',encoding='utf-8').write(f'# VIDEO DÀI kênh chính – Kho dự phòng: {title} (22/12/2026)\nCHI_CTA_CUOI = True\nS = {{}}\nS[{key!r}] = {b.S!r}\nMETA = {M!r}\n')
    json.dump(M,open(q+'/meta.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print(key,len(b.S),'cảnh',sum(len(c['say'].split()) for c in b.S),'từ',len(title),sum(c['k']=='3d' for c in b.S),'3d')
