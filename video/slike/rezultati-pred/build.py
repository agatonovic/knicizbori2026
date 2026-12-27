# Председнички избори 27.12.2026 — прелиминарни резултати у Книћу
U=10252
C=[('Радомир Саичић','saicic.jpg',2888),('Ивица Дачић','dacic.jpg',478),('Богољуб Карић','karic.jpg',205)]
NEV=142; G=sum(v for _,_,v in C)+NEV; VAL=G-NEV
sr=lambda x,d=1: f"{x:.{d}f}".replace('.',',')
th=lambda n: f"{n:,}".replace(',','.')
rows=''
for i,(nm,img,v) in enumerate(C):
    y=430+i*300; p=100*v/G; w=560*v/C[0][2]; win=i==0
    rows+=f'''<img class="a" src="{img}" style="left:64px;top:{y}px;width:220px;height:220px;border-radius:50%;object-fit:cover;{'outline:6px solid #c0152f;outline-offset:4px' if win else ''}">
<div class="a" style="left:330px;top:{y+6}px;font-family:Oswald;font-weight:700;font-size:54px;text-transform:uppercase;color:#0b0f1e">{nm}</div>
<div class="a" style="left:330px;top:{y+92}px;width:{w}px;height:44px;background:{'#c0152f' if win else '#7e8bb5'}"></div>
<div class="a" style="left:330px;top:{y+150}px;font-family:JBM;font-weight:700;font-size:58px;color:{'#ac1129' if win else '#0b0f1e'}">{sr(p)}%<span style="font-size:30px;font-weight:500;color:#5c678f;margin-left:22px">{th(v)} гласова</span></div>'''
html=f'''<!doctype html><html lang="sr-Cyrl"><head><meta charset="utf-8"><style>
@font-face{{font-family:Oswald;src:url(assets/Oswald-var.woff2)}}@font-face{{font-family:Inter;src:url(assets/Inter-var.woff2)}}@font-face{{font-family:JBM;src:url(assets/JetBrainsMono-var.woff2)}}
body{{margin:0}}#c{{position:relative;width:1080px;height:1920px;background:#fff;overflow:hidden;font-family:Inter;color:#0b0f1e}}.a{{position:absolute}}
.st{{position:absolute;width:290px}}.st .v{{font-family:JBM;font-weight:700;font-size:56px;color:#16265a;line-height:1}}.st .l{{font-family:Inter;font-weight:600;font-size:24px;line-height:1.3;color:#414a6d;margin-top:10px}}
</style></head><body><div id="c">
<div class="a" style="left:64px;top:58px;font-family:Oswald;font-weight:500;font-size:30px;letter-spacing:.18em;color:#253f87">ПРЕДСЕДНИЧКИ ИЗБОРИ · 27. ДЕЦЕМБАР 2026.</div>
<img class="a" src="assets/logo.png" style="right:56px;top:40px;width:160px;height:160px" alt="Кнић без рудника">
<div class="a" style="left:64px;top:110px;width:800px;font-family:Oswald;font-weight:700;font-size:92px;line-height:.92;text-transform:uppercase">Резултати<br>у Книћу</div>
<div class="a" style="left:64px;top:295px;padding:8px 16px;border:3px solid #0b0f1e;font-family:Oswald;font-weight:600;font-size:26px;letter-spacing:.06em">ПРЕЛИМИНАРНО · СВИХ 36 БИРАЧКИХ МЕСТА</div>
{rows}
<div class="a" style="left:64px;top:1340px;width:952px;border-top:3px solid #e1e6f4"></div>
<div class="st" style="left:64px;top:1380px"><div class="v">{sr(100*G/U,2)}%</div><div class="l">излазност<br><b style="font-family:JBM;color:#0b0f1e">{th(G)}</b> од {th(U)} бирача</div></div>
<div class="st" style="left:395px;top:1380px"><div class="v">{NEV}</div><div class="l">неважећих листића<br>({sr(100*NEV/G)}% гласалих)</div></div>
<div class="st" style="left:726px;top:1380px"><div class="v">72,27%</div><div class="l">излазност на<br>парламентарним<br>25. октобра</div></div>
<div class="a" style="left:64px;top:1610px;width:952px;font-family:Inter;font-weight:500;font-size:26px;line-height:1.4;color:#414a6d">Излазност на ранијим председничким изборима у Книћу:<br>2012. <b style="font-family:JBM;color:#0b0f1e">68,76%</b> · 2017. <b style="font-family:JBM;color:#0b0f1e">54,82%</b> · 2022. <b style="font-family:JBM;color:#0b0f1e">60,57%</b></div>
<div class="a" style="left:0;right:0;bottom:0;height:120px;background:#e4e8f6;padding:16px 64px;box-sizing:border-box;font-family:JBM;font-size:19px;line-height:1.45;color:#5c678f">Прелиминарно: подаци са свих 36 бирачких места, нису верификовани. % од броја гласалих ({th(G)}). Раније: РЗС. Коначне резултате објављује РИК.<br>Група грађана Кнић без рудника · #KnicBezRudnika #Knic</div>
</div></body></html>'''
open('index.html','w').write(html); print(G,VAL,[round(100*v/G,2) for _,_,v in C],round(100*G/U,2))
