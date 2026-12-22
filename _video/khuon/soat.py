import sys,re;sys.path.insert(0,'/home/claude/full/r/_video')
import os;os.chdir('/home/claude/full/r/_video')
import kiem_loi,collections
for lo,k in(('dp11','DP2212SP'),('dp12','DP2212EN'),('dp13','DP2212DT'),('dp14','DP2212HD'),('dp15','DP2212TX')):
    g={};exec(open(f'queue/20261222_{lo}/video_dai.py').read(),g);S=g['S'][k];M=g['META'][k]
    L=[dict(c,loi=c['say']) for c in S]
    print('==',k,kiem_loi.kiem(L[:-1],L[-1],False,True))
    w=sum(len(c['say'].split()) for c in S);pk=sum(c['k']=='3d' and c['set']=='phongkhach' for c in S);d3=sum(c['k']=='3d' for c in S)
    print('  từ',w,'phòng khách',pk,'/',d3,'cảnh',len(S),collections.Counter(c['k'] for c in S).most_common(4))
    for c in S:
        for x in c['cap']:
            if len(x)>29: print('  cap dài',len(x),x)
        for x in c.get('items',[]):
            if len(x[0])>32: print('  item dài',x[0])
        if c['k']=='giay':
            for x in c['giay']['dieu']:
                if len(x[0])>36 or len(x[1])>32: print('  giay dài',x)
        t=c['say'];
        if re.search(r'\d',t): print('  số chữ số',t[:60])
        if re.search(r'môi giới|MBS|hư cấu|bạn |một phần',t): print('  CẤM',t[:80])
    t=M['title'];print('  title',len(t),t,'| 40 đầu có số:',bool(re.search(r'\d',t[:40])))
