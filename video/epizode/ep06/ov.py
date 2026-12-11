import asyncio,os,json
from playwright.async_api import async_playwright
subs=json.load(open('goca_subs.json'))
head=open('head_style.txt').read()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1080,'height':1920})
        html='<!doctype html><html><head><meta charset="utf-8">'+head+'<style>html,body,#stage{background:transparent!important}</style></head><body><div id="stage"><div id="sub"><span id="subt"></span></div>'+ \
        '<div id="badge" class="abs" style="left:64px;top:150px;padding:10px 20px;background:#16265a;color:#fff;font-family:JBM;font-size:28px">Седница СО Кнић · 11.12.2026.</div>'+ \
        '<div id="lt" class="abs" style="left:64px;top:1150px"><div class="disp" style="display:inline-block;background:#16265a;color:#fff;font-size:72px;padding:10px 24px 14px">Гордана Обрадовић</div><br><div style="display:inline-block;background:#fff;color:#0b0f1e;font-family:Inter;font-weight:600;font-size:30px;padding:10px 24px">одборница СО Кнић · ГГ „Ви одлучујете – Кнић без рудника“</div></div></div></body></html>'
        open('ovpage.html','w').write(html)
        await pg.goto('file://'+os.getcwd()+'/ovpage.html'); await pg.evaluate('document.fonts.ready')
        await pg.evaluate("document.getElementById('sub').style.display='none';document.getElementById('lt').style.display='none'")
        await pg.screenshot(path='ov/badge.png',omit_background=True)
        await pg.evaluate("document.getElementById('badge').style.display='none';document.getElementById('lt').style.display='block'")
        await pg.screenshot(path='ov/lt.png',omit_background=True)
        await pg.evaluate("document.getElementById('lt').style.display='none';document.getElementById('sub').style.display='block';document.getElementById('subt').style.background='rgba(255,255,255,.92)'")
        for i,(a,e,txt) in enumerate(subs):
            await pg.evaluate("t=>document.getElementById('subt').textContent=t",txt)
            await pg.screenshot(path=f'ov/s{i:02d}.png',omit_background=True)
        await b.close()
asyncio.run(main())
