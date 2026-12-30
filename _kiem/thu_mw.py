import sys,subprocess,json,collections; sys.path.insert(0,'.')
import hncodec
a=hncodec.load('data/mw.bin'); sa=hncodec.load('data/sec.bin')['m']
print(subprocess.run([sys.executable,'mw.py'],capture_output=True,text=True))
m=hncodec.load('data/mw.bin'); L=hncodec.load('data/c/live.bin'); rec=hncodec.load('data/c/recent.bin')['b']; S=hncodec.load('data/c/syms.bin')['s']; sb=hncodec.load('data/sec.bin')['m']
for k in ('updated','date','n','breadth','up','dn','topv','sec','vn'): print(k,a[k],'\n   ->',m[k])
print('trung',[x for x,c in collections.Counter(r[0] for r in m['heat']).items() if c>1],'nganh',len(sa),len(sb),'Khac',sum(v=='Khác' for v in sa.values()),sum(v=='Khác' for v in sb.values()))
print('bang',L['d'],L['t'],len(L['b']))
H=[x[0] for x in S if x[1]=='H']; ok=[s for s in H if rec.get(s) and rec[s][-1][0]==L['d'] and s in L['b']]
bad=[(s,L['b'][s],rec[s][-2:]) for s in ok if abs(L['b'][s][3]-rec[s][-1][4])>1]
print('HOSE',len(H),'co bang',sum(s in L['b'] for s in H),'doi chieu',len(ok),'sai gia',len(bad),bad[:6],'kl lech',sum(abs(L['b'][s][4]-rec[s][-1][5])>max(5,.05*rec[s][-1][5]) for s in ok),'khong bang',[s for s in H if s not in L['b']][:20])
