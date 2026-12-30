import sys,json,time,urllib.request
sys.path.insert(0,'.')
src=open('mw.py',encoding='utf-8').read().split('C = ["name"')[0]
exec(src)
X=set('ADC ALT AMC AME AMV API APS ARM ATS BAB BAX BBS BCC BCF BED BKC BNA BPC BTS BTW BVS BXH C69 CAG CAN CAP CAR CCR CDN CEO CET CIA CJC CKV CLH CLM CMC CMS CPC CSC CST CTB CTP CTT CX8 D11 DAD DAE DC2 DHP DHT DIH DL1 DNC DNP DP3 DS3 DST DTD DTG DTK DVM DXP EBS ECI EID EVS FID GDW GIC GKM GLT GMA GMX HAD HAT HBS HCC HCT HDA HEV HGM HHC HJS HKT HLC HLD HMH HMR HOM HTC HUT HVT ICG IDC IDJ IDV INC INN IPA ITQ IVS KDM KHS KKC KMT KSD KSF KST KSV KTS L14 L18 L40 LAS LBE LCD LDP LHC LIG MAC MAS MBG MBS MCC MCF MCO MDC MED MEL MIC MKV MST MVB NAG NAP NBC NBP NBW NDN NDX NET NFC NHC NRC NSH NST NTH NTP NVB OCH ONE PBP PCE PCH PCT PDB PEN PGN PGS PGT PHN PIA PIC PJC PLC PMB PMC PMP PMS POT PPE PPP PPS PPT PPY PRC PRE PSC PSD PSE PSI PSW PTD PTI PTS PTX PV2 PVB PVC PVG PVI PVS QHD QST QTC RCL S55 S99 SAF SCG SCI SD5 SD9 SDC SDG SDN SDU SEB SED SFN SGC SGD SGH SHE SHN SHS SJ1 SJE SLS SMN SMT SPC SRA SSM STC STP SVN SZB TA9 TD6 TDT TET TFC THB THD THS THT TIG TJC TKU TMB TMC TMX TNG TOT TPP TSB TTC TTH TTL TTT TV3 TV4 TVC TVD TXM UNI V12 V21 VBC VC1 VC2 VC3 VC6 VC7 VC9 VCC VCM VCS VDL VE1 VE3 VE4 VFS VGP VGS VHE VHL VIF VIG VIT VLA VMC VMS VNC VNF VNR VNT VSA VSM VTC VTH VTJ VTV VTZ WCS WSS X20'.split())
import hncodec
rec=hncodec.load('data/c/recent.bin')['b']
def t(f):
    try: return f()
    except (SystemExit,Exception) as e: return 'LOI '+str(e)[:120]
C=["name","close","change","change_abs","volume","market_cap_basic","type"]
time.sleep(0)
H={x['d'][0]:x['d'] for x in scan('HOSE',C)}; N={x['d'][0]:x['d'] for x in scan('HNX',C)}; U={x['d'][0]:x['d'] for x in scan('UPCOM',C)}
print('HOSE',len(H),'HNX',len(N),'UPCOM',len(U),'ma chuyen',len(X),'co o HOSE',len(X&set(H)),'co o HNX',len(X&set(N)),'ca hai',len(X&set(H)&set(N)),'chi HNX',len((X&set(N))-set(H)),'khong dau',len(X-set(H)-set(N)), 'HNX khong thuoc X',sorted(set(N)-X)[:10],'trung UPCOM/HOSE',sorted(set(U)&set(H))[:10],'UP/HNX',sorted(set(U)&set(N))[:10])
def dung(L,D):
    a=b=c=0
    for s in L:
        r=rec.get(s)
        if not r or D[s][1] is None: c+=1; continue
        r=r[-1]; p=round(D[s][1]/10)
        if abs(p-r[4])<=1: a+=1
        else: b+=1
    return dict(khop=a,sai=b,khongso=c)
print('HOSE row cua ma chuyen',dung(X&set(H),H)); print('HNX row khi co ca hai',dung(X&set(H)&set(N),N)); O=sorted((X&set(N))-set(H)); print('HNX row chi HNX',dung(O,N))
print('chi HNX vd',[(s,N[s][1],N[s][4],rec.get(s,[None])[-1]) for s in O[:8]])
print('khong dau',sorted(X-set(H)-set(N)))
for col in ('last_bar_update_time','time','update_time','subsession','update_mode','typespecs','is_primary'):
    r=t(lambda:[(x['d']) for x in post({"symbols":{"tickers":["HOSE:THD","HNX:THD","HOSE:FPT","HNX:"+O[0] if O else "HNX:THD"]},"columns":["name","exchange",col]})]); print(col,r)
def g(u):
    with urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=20) as r: return json.load(r)
print('VPS',t(lambda:[{k:x.get(k) for k in ('sym','r','lastPrice','lot','openPrice','highPrice','lowPrice','avePrice')} for x in g('https://bgapidatafeed.vps.com.vn/getliststockdata/THD,BAB,FPT')]))
print('FINFO',str(t(lambda:g('https://api-finfo.vndirect.com.vn/v4/stock_prices?q=code:THD~date:gte:2026-12-28&size=5&sort=date')))[:700])
