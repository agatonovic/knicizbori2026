import asyncio,subprocess,os,sys
from playwright.async_api import async_playwright
FPS=30; t0=float(sys.argv[1]); t1=float(sys.argv[2]); out=sys.argv[3]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.goto('file://'+os.getcwd()+'/index.html'); await pg.evaluate('window.ready')
        n=round((t1-t0)*FPS)
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for i in range(n):
            await pg.evaluate(f'render({t0+i/FPS})')
            ff.stdin.write(await pg.screenshot(type='jpeg',quality=94,clip={'x':0,'y':0,'width':1080,'height':1920}))
        ff.stdin.close(); ff.wait(); await b.close(); print('done',out,n)
asyncio.run(main())
