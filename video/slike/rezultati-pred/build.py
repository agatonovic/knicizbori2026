import json,re
from shapely.geometry import Polygon as Pg, MultiPolygon as MP
from shapely.ops import polylabel
R=json.load(open('rows.json'))  # bm, glasali, nev, vazeci, K, D, S, upisani
names=['Честин (Бајчетина)','Балосаве','Врбета','Баре','Бечевица','Борач','Брњица','Дубрава','Бумбарево Брдо','Вучковица','Гривац','Гружа 1','Гружа 2 (Грабовац)','Губеревац 1','Губеревац 2','Гунцати 1','Гунцати 2 (Пољци)','Драгушица','Жуње','Забојница (Суморовац)','Кикојевац','Кнежевац','Кнић 1 (Рибеш)','Кнић 2 (Доња мала)','Кнић 3 (Горња мала)','Коњуша (Брестовац)','Лесковац','Липница','Љубић','Љуљаци','Опланић','Пајсијевић','Претоке','Радмиловић','Топоница (Кусовац)','Рашковић']
NAS={'Bajčetina':[1],'Čestin':[1],'Balosave':[2],'Vrbeta':[3],'Bare':[4],'Bečevica':[5],'Borač':[6],'Brnjica':[7],'Dubrava':[8],'Bumbarevo Brdo':[9],'Vučkovica':[10],'Grivac':[11],'Gruža':[12],'Grabovac':[13],'Guberevac':[14,15],'Guncati':[16,17],'Dragušica':[18],'Žunje':[19],'Zabojnica':[20],'Sumorovac':[20],'Kikojevac':[21],'Kneževac':[22],'Knić':[23,24,25],'Konjuša':[26],'Brestovac':[26],'Leskovac':[27],'Lipnica':[28],'Ljubić':[29],'Ljuljaci':[30],'Oplanić':[31],'Pajsijević':[32],'Pretoke':[33],'Radmilović':[34],'Toponica':[35],'Kusovac':[35],'Rašković':[36]}
sr=lambda x,d=1: f"{x:.{d}f}".replace('.',',')
th=lambda n: f"{n:,}".replace(',','.')
row={r[0]:r for r in R}
G=sum(r[1] for r in R); NEV=sum(r[2] for r in R); K=sum(r[4] for r in R); Dd=sum(r[5] for r in R); S=sum(r[6] for r in R); U=10252
sp={k:100*row[k][6]/row[k][1] for k in row}
lo,hi=min(sp.values()),max(sp.values())
def col(p):
    t=(p-lo)/(hi-lo); a=(251,232,235); b=(192,21,47)
    return '#%02x%02x%02x'%tuple(round(a[i]+(b[i]-a[i])*t) for i in range(3))
D=json.loads(open('data.js').read()[len('window.MAPD='):-1])
def poly(dd):
    rings=[[tuple(map(float,q.split(','))) for q in r.strip().split()] for r in re.findall(r'M([^MZ]+)Z?',dd)]
    m=MP([Pg(r) for r in rings if len(r)>2]).buffer(0)
    return max(m.geoms,key=lambda x:x.area) if m.geom_type=='MultiPolygon' else m
PP={n['l']:poly(n['d']) for n in D['nas']}
paths=''
for n in D['nas']:
    ks=NAS[n['l']]; p=100*sum(row[k][6] for k in ks)/sum(row[k][1] for k in ks)
    paths+=f'<path d="{n["d"]}" fill="{col(p)}" stroke="#ffffff" stroke-width="4"/>'
paths+=f'<path d="{D["jezero"]}" fill="#b7c4ee" opacity=".7"/><path d="{D["opstina"]}" fill="none" stroke="#7d8cbd" stroke-width="4"/>'
BMN={1:'Čestin',20:'Zabojnica',26:'Konjuša',35:'Toponica'}
for k,v in NAS.items():
    for b in v: BMN.setdefault(b,k)
off={23:(-36,14),24:(36,14),25:(0,-44),14:(-31,0),15:(31,0),16:(-31,0),17:(31,0)}
dots=''
for k in range(1,37):
    c=polylabel(PP[BMN[k]],tolerance=1.0); o=off.get(k,(0,0)); x,y=round(c.x+o[0],1),round(c.y+o[1],1)
    dots+=f'<circle cx="{x}" cy="{y}" r="27" fill="#16265a" stroke="#fff" stroke-width="5"/><text x="{x}" y="{y+11}" text-anchor="middle" font-family="JBM" font-weight="700" font-size="30" fill="#fff">{k}</text>'
summ=''
for i,(nm,v,c) in enumerate([('Радомир Саичић',S,'#c0152f'),('Ивица Дачић',Dd,'#7e8bb5'),('Богољуб Карић',K,'#7e8bb5')]):
    y=i*96; w=190*v/S
    summ+=f'<text x="0" y="{y+28}" font-family="Inter" font-weight="700" font-size="28" fill="#0b0f1e">{nm}</text><rect x="0" y="{y+40}" width="{w}" height="28" fill="{c}"/><text x="{w+12}" y="{y+64}" font-family="JBM" font-weight="700" font-size="30" fill="{"#ac1129" if i==0 else "#0b0f1e"}">{sr(100*v/G)}% <tspan font-size="22" font-weight="500" fill="#5c678f">{th(v)}</tspan></text>'
trs=''
for i in range(18):
    for k in (i+1,i+19):
        r=row[k]; g=r[1]
        trs+=f'<div class="r"><span class="n">{k}</span><span class="m">{names[k-1]}</span><span class="p" style="color:#ac1129">{sr(100*r[6]/g)}</span><span class="p">{sr(100*r[5]/g)}</span><span class="p">{sr(100*r[4]/g)}</span></div>'
hh='<div class="hh"><span>БМ</span><span></span><span style="text-align:right;color:#ac1129">Саичић</span><span style="text-align:right">Дачић</span><span style="text-align:right">Карић</span></div>'
mx=max(sp,key=sp.get); mn=min(sp,key=sp.get)
html=f'''<!doctype html><html lang="sr-Cyrl"><head><meta charset="utf-8"><style>
@font-face{{font-family:Oswald;src:url(assets/Oswald-var.woff2)}}@font-face{{font-family:Inter;src:url(assets/Inter-var.woff2)}}@font-face{{font-family:JBM;src:url(assets/JetBrainsMono-var.woff2)}}
body{{margin:0}}#c{{position:relative;width:1080px;height:1920px;background:#fff;overflow:hidden;font-family:Inter;color:#0b0f1e}}.a{{position:absolute}}
.grid{{display:grid;grid-template-columns:1fr 1fr;column-gap:40px}}
.r{{display:grid;grid-template-columns:34px 1fr 74px 64px 60px;align-items:baseline;border-bottom:1px solid #e1e6f4;padding:2px 0;font-size:19px;line-height:1.95}}
.n{{font-family:JBM;color:#253f87}}.m{{font-weight:600;white-space:nowrap;overflow:hidden}}.p{{font-family:JBM;font-weight:700;text-align:right}}
.hh{{display:grid;grid-template-columns:34px 1fr 74px 64px 60px;font-size:17px;font-weight:700;color:#414a6d;border-bottom:2px solid #7d8cbd;padding-bottom:4px}}
</style></head><body><div id="c">
<div class="a" style="left:64px;top:58px;font-family:Oswald;font-weight:500;font-size:30px;letter-spacing:.18em;color:#253f87">ПРЕДСЕДНИЧКИ ИЗБОРИ · 27. ДЕЦЕМБАР 2026.</div>
<img class="a" src="assets/logo.png" style="right:56px;top:40px;width:160px;height:160px">
<div class="a" style="left:64px;top:110px;width:820px;font-family:Oswald;font-weight:700;font-size:92px;line-height:.92;text-transform:uppercase">Резултати<br>по местима</div>
<div class="a" style="left:64px;top:295px;padding:8px 16px;border:3px solid #0b0f1e;font-family:Oswald;font-weight:600;font-size:26px;letter-spacing:.06em">ПРЕЛИМИНАРНО · СВИХ 36 БИРАЧКИХ МЕСТА</div>
<div class="a lbl" style="left:64px;top:385px;font-family:Inter;font-weight:700;font-size:24px;letter-spacing:.06em;color:#414a6d">ОПШТИНА КНИЋ · % ГЛАСАЛИХ</div>
<img class="a" src="saicic.jpg" style="left:64px;top:428px;width:82px;height:82px;border-radius:50%;object-fit:cover;outline:4px solid #c0152f;outline-offset:2px">
<img class="a" src="dacic.jpg" style="left:64px;top:524px;width:82px;height:82px;border-radius:50%;object-fit:cover">
<img class="a" src="karic.jpg" style="left:64px;top:620px;width:82px;height:82px;border-radius:50%;object-fit:cover">
<svg class="a" style="left:166px;top:425px" width="400" height="290" viewBox="0 0 400 290">{summ}</svg>
<div class="a" style="left:64px;top:730px;width:470px;font-size:23px;line-height:1.45;color:#0b0f1e">Гласало <b style="font-family:JBM">{th(G)}</b> од {th(U)} · <b style="font-family:JBM">{sr(100*G/U,2)}%</b><br>Неважећих <b style="font-family:JBM">{NEV}</b> ({sr(100*NEV/G)}%)<br><span style="color:#414a6d">Саичић највише: <b>{names[mx-1]}</b> <b style="font-family:JBM;color:#ac1129">{sr(sp[mx])}%</b><br>најмање: <b>{names[mn-1]}</b> <b style="font-family:JBM">{sr(sp[mn])}%</b></span></div>
<svg class="a" style="left:560px;top:370px" width="460" height="482" viewBox="0 0 1000 1049">{paths}{dots}</svg>
<div class="a" style="left:600px;top:862px;display:flex;align-items:center;gap:12px;font-family:JBM;font-size:20px;color:#414a6d">{sr(lo)}% <span style="display:inline-block;width:150px;height:14px;background:linear-gradient(90deg,#fbe8eb,#c0152f)"></span> {sr(hi)}% Саичић</div>
<div class="a" style="left:64px;top:930px;width:952px"><div class="grid">{hh}{hh}</div><div class="grid">{trs}</div></div>
<div class="a" style="left:0;right:0;bottom:0;height:120px;background:#e4e8f6;padding:16px 64px;box-sizing:border-box;font-family:JBM;font-size:19px;line-height:1.45;color:#5c678f">Прелиминарно: записници са свих 36 бирачких места, нису верификовани. % од броја гласалих на бирачком месту. Коначне резултате објављује РИК.<br>Група грађана Кнић без рудника · #KnicBezRudnika #Knic</div>
</div></body></html>'''
open('index.html','w').write(html); print(G,NEV,S,Dd,K,mx,mn)
