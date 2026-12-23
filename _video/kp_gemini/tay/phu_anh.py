# lô nào đã đủ ảnh chọn tay
import re,glob
K=[l.rstrip("\n").split("\t") for l in open("_video/khai_niem_anh.tsv") if l.strip()]
GD=dict(l.rstrip("\n").split("\t") for l in open("_video/anh_ghi_de.tsv") if "\t" in l)
have={l.split('\t')[0] for l in open('_video/anh_chon.tsv')}
for f in sorted(glob.glob("/home/claude/kp/tay/b*.txt"),key=lambda x:int(re.findall(r'\d+',x)[-1])):
  t=set()
  for l in open(f):
    p=l.rstrip("\n").split("|"); q=(p[1] if p[0]=="T" else p[6] if p[0][:1]=="=" and len(p)>6 else "").strip()
    if not q: continue
    b=max(((len(m.group()),k[0]) for k in K if (m:=re.search(k[2],q+' '))),default=(0,'?'+q)); m0=GD.get(q,b[1])
    if m0 not in have: t.add(m0)
  print(f.split('/')[-1],len(t),' '.join(sorted(t)))
