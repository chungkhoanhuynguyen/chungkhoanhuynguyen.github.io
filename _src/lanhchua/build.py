# Ghép các phần trong _src/lanhchua thành loanthelanhchua/index.html
# 3/12/2026: chèn từ điển i18n_en.json vào chỗ __DICT__ (file 01_ngon_ngu.js)
import glob,os,json
d=os.path.dirname(os.path.abspath(__file__))
out=''.join(open(f,encoding='utf8').read() for f in sorted(glob.glob(os.path.join(d,'[0-9][0-9]_*'))))
dic=json.load(open(os.path.join(d,'i18n_en.json'),encoding='utf8'))
out=out.replace('TRD=__DICT__','TRD='+json.dumps(dic,ensure_ascii=False,separators=(',',':')),1)
dst=os.path.join(d,'..','..','loanthelanhchua','index.html')
open(dst,'w',encoding='utf8').write(out[:-1])
print('built',len(out)//1024,'KB ->',os.path.normpath(dst))
