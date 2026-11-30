"""python3 shots.py <tag> [pages] [full]  -> /workspace/northpavers-work/<tag>_<page>_<w>.png"""
import asyncio,sys,functools,threading,http.server,socketserver
from playwright.async_api import async_playwright
TAG=sys.argv[1];PAGES=sys.argv[2].split(',') if len(sys.argv)>2 else ['index'];FULL=len(sys.argv)>3
BASE=None
import os
if os.environ.get('LIVE'): BASE='https://rgwebd.github.io/northpavers/'
else:
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self,*a):pass
    srv=socketserver.ThreadingTCPServer(('127.0.0.1',0),functools.partial(Q,directory='/workspace/northpavers-site'));threading.Thread(target=srv.serve_forever,daemon=True).start()
    BASE=f'http://127.0.0.1:{srv.server_address[1]}/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w,h in [(1440,900),(390,844)]:
            ctx=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=1)
            if not os.environ.get('INTRO'): await ctx.add_init_script("try{sessionStorage.setItem('npIntro','1')}catch(e){}")
            for n in PAGES:
                pg=await ctx.new_page()
                pg.on('pageerror',lambda e:print('ERR',e))
                await pg.goto(BASE+n+'.html',wait_until='domcontentloaded',timeout=60000)
                await pg.wait_for_timeout(int(os.environ.get('WAIT','2600')))
                if FULL:
                    H=await pg.evaluate('document.body.scrollHeight')
                    for y in range(0,H,500):
                        await pg.evaluate(f'scrollTo(0,{y})');await pg.wait_for_timeout(90)
                    await pg.wait_for_timeout(1500);await pg.evaluate('scrollTo(0,0)');await pg.wait_for_timeout(500)
                    await pg.screenshot(path=f'/workspace/northpavers-work/{TAG}_{n}_{w}.png',full_page=True)
                else:
                    await pg.screenshot(path=f'/workspace/northpavers-work/{TAG}_{n}_{w}.png')
                await pg.close()
        await b.close()
asyncio.run(main())
