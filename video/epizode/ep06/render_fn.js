let lastScene=null;
window.render=function(t){
 let cur=SC.find(s=>t>=s[1]&&t<s[2])[0];
 if(cur!==lastScene){document.querySelectorAll('.scene').forEach(e=>e.style.display='none');$(cur).style.display='block';lastScene=cur;}
 const s=SUBS.find(x=>t>=x[0]-0.05&&t<x[1]+0.25);
 const sub=$('subt');sub.textContent=s?s[2]:'';
 const dark=DARK[cur];
 sub.style.color=dark?'#ffffff':(cur==='so'?'#16265a':'#0b0f1e');
 sub.style.background=dark?'rgba(22,38,90,0)':'rgba(255,255,255,.92)';
 $('sub').style.display=(s&&!NOSUB[cur])?'block':'none';
 const src=SRC[cur];$('src').style.display=src?'flex':'none';if(src)$('src').textContent=src;
 if(cur==='sA1'){fade($('a1t'),t,0.15,.35,40);fade($('a1s'),t,A(3.25));['a1c0','a1c1','a1c2'].forEach((id,i)=>fade($(id),t,A([6.3,7.05,8.1][i]),.25,30));}
 if(cur==='sA2'){const p=eo(lin(t,A(10.0),A(10.6)));$('a2p').style.opacity=p;$('a2p').style.transform=`scale(${1.06-0.06*p})`;fade($('a2d'),t,A(10.4));fade($('a2n'),t,A(15.0),.35,40);}
 if(cur==='sC1'){fade($('c1n'),t,U(0.0),.35,40);fade($('c1r'),t,U(1.2));fade($('c1d'),t,U(3.0));fade($('c1k'),t,U(7.45));}
 if(cur==='sC2'){fade($('c2y'),t,U(12.0),.35,40);const p=eo(lin(t,U(12.9),U(13.15)));$('c2st').style.opacity=p;$('c2st').style.transform=`rotate(-6deg) scale(${1.35-0.35*p})`;
  fade($('c2h'),t,U(15.3));['c2l0','c2l1','c2l2'].forEach((id,i)=>fade($(id),t,U([19.01,21.4,23.9][i]),.25,24));fade($('c2n'),t,U(24.6));}
 if(cur==='sC3'){fade($('c3h'),t,U(26.1),.35,40);fade($('c3d'),t,U(28.0));const p=eo(lin(t,U(31.5),U(31.75)));$('c3a').style.opacity=p;$('c3a').style.transform=`scale(${1.15-0.15*p})`;$('c3a').style.transformOrigin='left center';}
 if(cur==='sC4'){fade($('c4h'),t,U(33.3),.35,40);['c4c0','c4c1','c4c2'].forEach((id,i)=>fade($(id),t,U([33.6,37.85,40.6][i]),.28,30));}
 if(cur==='sC5'){const q=eo(lin(t,U(47.3),U(47.6)));$('c5q').style.opacity=q;
  const v2=t<U(56.0);$('c5v2').style.display=v2?'block':'none';$('c5v1').style.display=v2?'none':'block';
  fade($('c5v2'),t,U(48.7),.35,60);fade($('c5v1'),t,U(56.0),.3,60);
  document.querySelectorAll('#sC5 .hl').forEach((h,i)=>{h.style.opacity=lin(t,U(i===0?50.8:57.3),U(i===0?51.1:57.6));});
  fade($('c5l'),t,U(49.2));}
 if(cur==='sC6'){fade($('c6a'),t,U(59.7),.35,40);fade($('c6b'),t,U(62.95),.3,40);fade($('c6c'),t,U(64.4),.3,30);}
 if(cur==='so'){drawLogo(t);$('sod').style.opacity=eo(lin(t,TAG+3.9,TAG+4.4));}
};
const IMGS=[...document.images].map(i=>i.decode().catch(()=>{}));
window.ready=Promise.all([document.fonts.ready,new Promise(r=>{if(LOGO.complete)r();else LOGO.onload=r;}),...IMGS]);
