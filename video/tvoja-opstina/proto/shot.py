import asyncio,os
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.goto('file://'+os.getcwd()+'/index.html'); await pg.evaluate('document.fonts.ready')
        await pg.locator('#stage').screenshot(path='p1.png')
        await pg.evaluate("focusOn(['so','po','nu','pr','ov'],6,'Општинско веће')"); await pg.evaluate("document.getElementById('ttl').innerHTML='Влада<br>у малом'")
        await pg.locator('#stage').screenshot(path='p2.png')
        await b.close()
asyncio.run(main())
