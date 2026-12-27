import json,sys
HOUR=sys.argv[1] if len(sys.argv)>1 else '10'
import json as _j
g=_j.load(open(f'p{HOUR}.json'))
u=_j.load(open('upisani.json'))
assert len(u)==36 and len(g)==36
if False: print('UPOZORENJE: zbir upisanih',sum(u),'≠ 10252')
import csv as _csv
_r=list(_csv.DictReader(open('../../../podaci/izlaznost_2026_knic_po_satima.csv')))
OCT={h:sum(int(x[f'glasalo_do_{h}h']) for x in _r) for h in (8,10,12,14,16,18,19,20)}; OCTU=10217
OCTP={h:100*v/OCTU for h,v in OCT.items()}
_rep=[i for i in range(36) if g[i] is not None]
if False:
    OCTP={h:100*sum(int(_r[i][f'glasalo_do_{h}h']) for i in _rep)/sum(int(_r[i]['upisani']) for i in _rep) for h in (8,10,12,14,16,18,19,20)}
names=['Честин (Бајчетина)','Балосаве','Врбета','Баре','Бечевица','Борач','Брњица','Дубрава','Бумбарево Брдо','Вучковица','Гривац','Гружа 1','Гружа 2 (Грабовац)','Губеревац 1','Губеревац 2','Гунцати 1','Гунцати 2 (Пољци)','Драгушица','Жуње','Забојница (Суморовац)','Кикојевац','Кнежевац','Кнић 1 (Рибеш)','Кнић 2 (Доња мала)','Кнић 3 (Горња мала)','Коњуша (Брестовац)','Лесковац','Липница','Љубић','Љуљаци','Опланић','Пајсијевић','Претоке','Радмиловић','Топоница (Кусовац)','Рашковић']
NAS={'Bajčetina':[1],'Čestin':[1],'Balosave':[2],'Vrbeta':[3],'Bare':[4],'Bečevica':[5],'Borač':[6],'Brnjica':[7],'Dubrava':[8],'Bumbarevo Brdo':[9],'Vučkovica':[10],'Grivac':[11],'Gruža':[12],'Grabovac':[13],'Guberevac':[14,15],'Guncati':[16,17],'Dragušica':[18],'Žunje':[19],'Zabojnica':[20],'Sumorovac':[20],'Kikojevac':[21],'Kneževac':[22],'Knić':[23,24,25],'Konjuša':[26],'Brestovac':[26],'Leskovac':[27],'Lipnica':[28],'Ljubić':[29],'Ljuljaci':[30],'Oplanić':[31],'Pajsijević':[32],'Pretoke':[33],'Radmilović':[34],'Toponica':[35],'Kusovac':[35],'Rašković':[36]}
REP=[i for i in range(36) if g[i] is not None]; PART=len(REP)<36
P=[(100*g[i]/u[i] if g[i] is not None else None) for i in range(36)]
G,U=sum(g[i] for i in REP),10252  # укупан број бирача у Книћу (по податку групе)
D=json.loads(open('data.js').read()[len('window.MAPD='):-1])
assert len(D['nas'])==36 and all(n['l'] in NAS for n in D['nas'])
lo,hi=min(P[i] for i in REP),max(P[i] for i in REP)
def col(p):
    f=(p-lo)/(hi-lo) if hi>lo else 1
    a=(0xea,0xee,0xfb); b=(0x25,0x3f,0x87)
    return '#%02x%02x%02x'%tuple(round(a[i]+(b[i]-a[i])*f) for i in range(3))
sr=lambda x,d=1: f"{x:.{d}f}".replace('.',',')
th=lambda n: f"{n:,}".replace(',','.')
# map
paths=''
for n in D['nas']:
    ks=NAS[n['l']]
    if any(g[k-1] is None for k in ks): paths+=f'<path d="{n["d"]}" fill="#f2f4fa" stroke="#e1e6f4" stroke-width="4"/>'; continue
    p=100*sum(g[k-1] for k in ks)/sum(u[k-1] for k in ks)
    paths+=f'<path d="{n["d"]}" fill="{col(p)}" stroke="#ffffff" stroke-width="4"/>'
paths+=f'<path d="{D["jezero"]}" fill="#b7c4ee" opacity=".6"/><path d="{D["opstina"]}" fill="none" stroke="#7d8cbd" stroke-width="4"/>'
import re as _re
from shapely.geometry import Polygon as _Pg, MultiPolygon as _MP
from shapely.ops import polylabel as _pl
def _poly(dd):
    rings=[[tuple(map(float,q.split(','))) for q in r.strip().split()] for r in _re.findall(r'M([^MZ]+)Z?',dd)]
    m=_MP([_Pg(r) for r in rings if len(r)>2]).buffer(0)
    return max(m.geoms,key=lambda x:x.area) if m.geom_type=='MultiPolygon' else m
_PP={n['l']:_poly(n['d']) for n in D['nas']}
BMN={1:'Čestin',20:'Zabojnica',26:'Konjuša',35:'Toponica'}
for _k,_v in NAS.items():
    for _b in _v: BMN.setdefault(_b,_k)
off={23:(-36,14),24:(36,14),25:(0,-44),14:(-31,0),15:(31,0),16:(-31,0),17:(31,0)}
dots=''
for k in range(1,37):
    c=_pl(_PP[BMN[k]],tolerance=1.0); o=off.get(k,(0,0)); x,y=round(c.x+o[0],1),round(c.y+o[1],1)
    dots+=f'<circle cx="{x}" cy="{y}" r="27" fill="#16265a" stroke="#fff" stroke-width="5"/><text x="{x}" y="{y+11}" text-anchor="middle" font-family="JBM" font-weight="700" font-size="30" fill="#fff">{k}</text>'
# comparison: 2022 (≈ процена, председнички + парламентарни истог дана) и 25.10.2026 (тачно, подаци са БМ)
E22={'8':2.0,'10':8.2,'12':19.6,'14':32.5,'16':43.5,'18':52.9,'19':56.7,'20':60.57}
E12={'10': 13.1, '12': 25.4, '14': 37.7, '16': 47.6, '18': 57.4, '19': 63.1, '20': 68.76}
E17={'10': 10.6, '12': 20.4, '14': 30.2, '16': 38.4, '18': 46.6, '19': 50.7, '20': 54.82}
h=int(HOUR)
CMP={HOUR:[(y,E[HOUR]) for y,E in (('2012',E12),('2017',E17),('2022',E22)) if HOUR in E]+[('25. окт.',OCTP[h])]}
AVGN={HOUR:round(OCTP[h]/100*10252)}
EXACT=HOUR=='20'
HIST={'2016':[2.9,10.5,22.0,34.1,45.5,56.3,66.24],'2020':[3.1,12.0,23.3,33.8,43.2,52.8,63.32],'2022':[2.0,8.2,19.6,32.5,43.5,52.9,60.57],'2023':[1.9,9.0,21.2,34.7,46.1,57.0,64.89]}
HRS=[8,10,12,14,16,18,20]
LINE = False
if LINE:
    import json as _jj
    SER={k:v for k,v in ((hh,_jj.load(open(f'p{hh}.json'))) for hh in ('8','10','12','14','16','18','19','20')) if True} if False else {}
    import os
    SER={hh:_jj.load(open(f'p{hh}.json')) for hh in ('8','10','12','14','16','18','19','20') if os.path.exists(f'p{hh}.json')}; Utot=sum(u)
    td=[(int(h),100*sum(v)/Utot) for h,v in sorted(SER.items(),key=lambda x:int(x[0]))]
    X=lambda h:60+(h-7)/13*390; Y=lambda v:330-v/80*310
    L=''
    for v in (0,20,40,60,80): L+=f'<line x1="60" x2="455" y1="{Y(v)}" y2="{Y(v)}" stroke="#e1e6f4" stroke-width="2"/><text x="0" y="{Y(v)+8}" font-family="JBM" font-size="20" fill="#5c678f">{v}%</text>'
    for h in (8,10,12,14,16,18,20): L+=f'<text x="{X(h)}" y="362" text-anchor="middle" font-family="JBM" font-size="19" fill="#414a6d">{h}</text>'
    OH=[8,10,12,14,16,18,19,20]
    L+=f'<polyline points="{" ".join(f"{X(hh)},{Y(OCTP[hh])}" for hh in OH)}" fill="none" stroke="#414a6d" stroke-width="4" stroke-dasharray="10 8"/>'
    L+=f'<polyline points="{" ".join(f"{X(h)},{Y(v)}" for h,v in td)}" fill="none" stroke="#c0152f" stroke-width="7"/>'
    for h,v in td: L+=f'<circle cx="{X(h)}" cy="{Y(v)}" r="7" fill="#c0152f"/>'
    L+=f'<text x="{X(td[-1][0])-12}" y="{Y(td[-1][1])-16}" text-anchor="end" font-family="JBM" font-weight="700" font-size="28" fill="#ac1129">данас {sr(td[-1][1])}%</text>'

if not LINE:
    cmp=CMP[HOUR]+[('данас',100*G/U)]
    mx=max(v for _,v in cmp)
    bars=''
    for i,(lab,v) in enumerate(cmp):
        y=i*(70 if len(cmp)<=3 else 58); today=lab=='данас'; avg=lab=='25. окт.'; w=250*v/mx
        fill='#c0152f' if today else ('#7e8bb5' if avg else '#253f87')
        bars+=f'<text x="0" y="{y+33}" font-family="Inter" font-weight="{800 if today else 600}" font-size="27" fill="{"#ac1129" if today else "#414a6d"}">{lab}</text>'
        bars+=f'<rect x="118" y="{y+8}" width="{w}" height="36" fill="{fill}"/>'
        bars+=f'<text x="{118+w+12}" y="{y+36}" font-family="JBM" font-weight="700" font-size="{30 if today else 26}" fill="{"#ac1129" if today else "#0b0f1e"}">{"≈" if (lab in ("2012","2017","2022") and not EXACT) else ""}{sr(v)}%</text>'
if not LINE: bars+=f'<line x1="118" x2="118" y1="0" y2="{350 if (EXACT or len(cmp)>3) else len(cmp)*70+10}" stroke="#0b0f1e" stroke-width="3"/>'
else: bars=L
diff=G-AVGN.get(HOUR,0)
rows=''
for i in range(18):
    for k in (i+1,i+19):
        rows+=f'<div class="r"><span class="n">{k}</span><span class="m">{names[k-1]}</span><span class="f">{(str(g[k-1]) if g[k-1] is not None else '—')}/{u[k-1]}</span><span class="p" style="{'color:#7e8bb5' if g[k-1] is None else ''}">{(sr(P[k-1])+'%') if g[k-1] is not None else 'нема'}</span></div>'
html=f'''<!doctype html><html lang="sr-Cyrl"><head><meta charset="utf-8"><style>
@font-face{{font-family:Oswald;src:url(assets/Oswald-var.woff2)}}@font-face{{font-family:Inter;src:url(assets/Inter-var.woff2)}}@font-face{{font-family:JBM;src:url(assets/JetBrainsMono-var.woff2)}}
body{{margin:0}}#c{{position:relative;width:1080px;height:1920px;background:#fff;overflow:hidden;font-family:Inter;color:#0b0f1e}}
.a{{position:absolute}}.nad{{font-family:Oswald;font-weight:500;font-size:30px;letter-spacing:.18em;color:#253f87}}
.t{{font-family:Oswald;font-weight:700;font-size:96px;line-height:.92;text-transform:uppercase}}
.grid{{display:grid;grid-template-columns:1fr 1fr;column-gap:44px}}
.r{{display:grid;grid-template-columns:38px 1fr 92px 80px;align-items:baseline;border-bottom:1px solid #e1e6f4;padding:5px 0;font-size:21px}}
.n{{font-family:JBM;color:#253f87}}.m{{font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:clip}}.f{{font-family:JBM;font-size:17px;color:#5c678f;text-align:right}}.p{{font-family:JBM;font-weight:600;text-align:right}}
</style></head><body><div id="c">
<div class="a nad" style="left:64px;top:58px">ПРЕДСЕДНИЧКИ ИЗБОРИ · 27. ДЕЦЕМБАР 2026.</div>
<img class="a" src="assets/logo.png" style="right:56px;top:40px;width:170px;height:170px" alt="Кнић без рудника">
<div class="a t" style="left:64px;top:110px;width:780px">Колико нас је<br>гласало до {HOUR} ч</div>
<div class="a" style="left:58px;top:290px;font-family:JBM;font-weight:500;font-size:150px;line-height:1;color:#16265a;letter-spacing:-.03em">{sr(100*G/U,2)}%</div>
<div class="a" style="left:640px;top:318px;font-size:34px;color:#253f87;line-height:1.3">општина Кнић<br><span style="font-family:JBM;font-size:34px;color:#0b0f1e">{th(G)}</span> од <span style="font-family:JBM;color:#0b0f1e">{th(U)}</span> бирача</div>
<div class="a" style="left:64px;top:470px;width:470px;font-family:Oswald;font-weight:600;font-size:32px;letter-spacing:.04em;line-height:1.1;color:#0b0f1e">{"РАСТ ИЗЛАЗНОСТИ КРОЗ ДАН" if LINE else ("КОНАЧНА ИЗЛАЗНОСТ РАНИЈЕ" if EXACT else "ДО "+HOUR+" Ч НА РАНИЈИМ ИЗБОРИМА")}<br><span style="font-family:Inter;font-weight:500;font-size:22px;color:#5c678f;letter-spacing:0">{"данас и 25. октобар, тачни подаци" if LINE else ("председнички 2012–2022 и 25. октобар" if EXACT else "председнички ≈ процена · 25. окт. тачно")}</span></div>
{"" if (EXACT or len(cmp)>3) else '<div class="a" style="left:64px;top:745px;width:470px"><div style="font-family:JBM;font-weight:500;font-size:80px;line-height:1;color:#16265a;letter-spacing:-.02em">'+("−" if diff<0 else "+")+th(abs(diff))+'</div><div style="font-family:Inter;font-weight:600;font-size:24px;line-height:1.3;color:#414a6d;margin-top:10px">бирача '+("мање" if diff<0 else "више")+" него 25. октобра у ово време</div></div>"}<svg class="a" style="left:64px;top:560px" width="470" height="{375 if LINE else 350}" viewBox="0 0 470 {375 if LINE else 350}">{bars}</svg>
<div class="a" style="left:64px;top:{938 if LINE else 920}px;width:480px;font-size:{21 if LINE else 25}px;line-height:1.35;color:#0b0f1e">{("<span style=\"color:#c0152f;font-weight:800\">━</span> данас &nbsp;<span style=\"color:#414a6d\">┅</span> 25. октобар 2026.<br>25. октобра до "+HOUR+" ч: <b style=\"font-family:JBM\">"+sr(OCTP[int(HOUR)],2)+"%</b> · данас: <b style=\"font-family:JBM;color:#ac1129\">"+sr(100*G/U,2)+"%</b>") if LINE else ("Излазност од 25. октобра на данашњем<br>списку: "+"<b style=\"font-family:JBM\">"+th(AVGN[HOUR])+"</b> бирача · данас <b style=\"font-family:JBM;color:#ac1129\">"+th(G)+"</b>")}</div>
<svg class="a" style="left:540px;top:455px" width="500" height="524" viewBox="0 0 1000 1049">{paths}{dots}</svg>
<div class="a" style="left:560px;top:990px;width:460px;display:flex;align-items:center;gap:10px;font-family:JBM;font-size:21px;color:#414a6d"><span>{sr(lo)}%</span><span style="display:inline-block;width:90px;height:14px;background:linear-gradient(90deg,#eaeefb,#253f87)"></span><span>{sr(hi)}%</span><span style="font-family:Inter">{'· сиво: нема' if PART else 'излазност'}</span></div>
<div class="a grid" style="left:64px;top:1045px;width:952px">{rows}</div>
<div class="a" style="left:0;right:0;bottom:0;height:172px;background:#e4e8f6;padding:16px 64px;box-sizing:border-box;font-family:JBM;font-size:21px;line-height:1.45;color:#5c678f">Изашло до {HOUR}:00 по бирачком месту (бр. · место · гласало/уписано · %).{' За '+str(36-len(REP))+' БМ још нема података (сиво).' if PART else ''} Извор: подаци са бирачких места; списак: РИК. 25. окт.: подаци са БМ. {'Раније: коначна излазност у Книћу (РЗС).' if EXACT else 'Председнички 2012–2022: ≈ процена (сатни подаци РИК-а за Србију прерачунати на Кнић).'}<br>Група грађана Кнић без рудника · #KnicBezRudnika #Knic</div>
</div></body></html>'''
open(f'k{HOUR}.html','w').write(html)
print(G,U,sr(100*G/U,2),diff,sr(lo),sr(hi))
