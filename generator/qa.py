"""Playwright QA for the North Pavers demo. usage: python3 qa.py [local|base_url] [widths]"""
import asyncio,sys,json,functools,threading,http.server,socketserver,re
from playwright.async_api import async_playwright
PAGES=['index','services','pool-decks','driveways-walkways','patios-outdoor-kitchens','gallery','reviews','about','contact']
BASE=sys.argv[1] if len(sys.argv)>1 and sys.argv[1]!='local' else None
WIDTHS=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else [1440,390]
LIVE=bool(BASE)
if not BASE:
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self,*a):pass
    srv=socketserver.ThreadingTCPServer(('127.0.0.1',0),functools.partial(Q,directory='/workspace/northpavers-site'));threading.Thread(target=srv.serve_forever,daemon=True).start()
    BASE=f'http://127.0.0.1:{srv.server_address[1]}/'
if LIVE: PAGES=PAGES+['404','nope-missing']
fails=[]
def F(m): fails.append(m); print('FAIL',m,flush=True)
BANNED=[r'\bLesby\b',r'Maradiaga',r'Diego',r'888[- ]?2132',r'info@northpavers',r'\bowner\b',r'licensed',r'insured',r'certified',r'warrant',r'\$\d',r'since 20\d\d',r'years in business',r'Anthony',r'\btext us\b',r'\bSMS\b']
JS=r"""async()=>{
 document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager');const H=document.body.scrollHeight;for(let y=0;y<H;y+=500){scrollTo(0,y);await new Promise(r=>setTimeout(r,60))}
 scrollTo(0,document.body.scrollHeight);await new Promise(r=>setTimeout(r,2600));
 const imgs=[...document.images];
 const broken=imgs.filter(i=>i.getAttribute('src')&&(!i.complete||i.naturalWidth===0)).map(i=>i.getAttribute('src'));
 const hidden=[...document.querySelectorAll('[data-r],.split .w>span,.ly')].filter(e=>e.offsetParent!==null&&!e.closest('[hidden]')).filter(e=>+getComputedStyle(e).opacity<.5||Math.abs(new DOMMatrix(getComputedStyle(e).transform).m42)>5).map(e=>e.className||e.tagName).slice(0,5);
 const counters=[...document.querySelectorAll('[data-v]')].map(g=>[(+g.dataset.v).toFixed(+g.dataset.dec||0),g.textContent.trim()]);
 const txt=document.body.innerText;
 const ph=/\{[A-Z_]+\}/.test(txt);
 const base=imgs.filter(i=>!/brand\/|sketch-/.test(i.getAttribute('src')||'')&&!i.closest('.tlb')).map(i=>(i.getAttribute('src')||'').replace(/^.*\//,'').replace(/-\d+\.webp$/,''));
 const ld=[...document.querySelectorAll('script[type="application/ld+json"]')].map(s=>s.textContent);
 const tim=[];const tw=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let nd;while(nd=tw.nextNode()){if(/\bTim\b/.test(nd.textContent)&&!nd.parentElement.closest('.rv,.rc'))tim.push(nd.textContent.slice(0,40))}
 return {ph,txt,ow:document.documentElement.scrollWidth,vw:innerWidth,broken,hidden,counters,imgs:base,ld,tim,h1:document.querySelectorAll('h1').length,title:document.title,
   ring:[...document.querySelectorAll('body *')].some(e=>{const s=getComputedStyle(e);return s.position==='fixed'&&s.pointerEvents==='none'&&s.borderRadius==='50%'&&e.offsetWidth<80&&e.offsetWidth>8}),
   wide:[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.right>innerWidth+1&&r.width>0&&getComputedStyle(e).position!=='fixed'&&!e.closest('.mq-wrap,.bgword,.strip,.cb-words,.mnav,.jump,.sun,.cb-sun,.caust,.intro')}).slice(0,4).map(e=>e.tagName+'.'+e.className)}
}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w,h in [(x,900 if x>800 else 844) for x in WIDTHS]:
            for rm in ['no-preference','reduce']:
                ctx=await b.new_context(viewport={'width':w,'height':h},reduced_motion=rm)
                await ctx.add_init_script("try{sessionStorage.setItem('npIntro','1')}catch(e){}")
                if not LIVE: await ctx.route(re.compile(r'.*maps\.google\.com.*'),lambda r:r.abort())
                for n in PAGES:
                    pg=await ctx.new_page(); errs=[]
                    pg.on('console',lambda m,errs=errs: m.type=='error' and 'maps' not in m.text and 'ERR_FAILED' not in m.text and '404' not in m.text and errs.append(m.text))
                    pg.on('pageerror',lambda ex,errs=errs: errs.append(str(ex)))
                    resp=await pg.goto(BASE+n+'.html' if n!='nope-missing' else BASE+'nope-missing/',wait_until='domcontentloaded',timeout=60000)
                    await pg.wait_for_timeout(900)
                    res=await pg.evaluate(JS); tag=f'{n}@{w}/{rm}'
                    if resp.status!=200 and n not in('404','nope-missing'): F(f'{tag} status {resp.status}')
                    if res['ow']>res['vw']: F(f'{tag} overflow {res["ow"]}>{res["vw"]} {res["wide"]}')
                    if res['broken']: F(f'{tag} broken {res["broken"][:4]}')
                    if res['hidden']: F(f'{tag} hidden {res["hidden"]}')
                    for want,got in res['counters']:
                        if want!=got: F(f'{tag} counter {want}!={got}')
                    if res['ph']: F(f'{tag} placeholder leak')
                    if res['h1']!=1: F(f'{tag} h1 {res["h1"]}')
                    if res['ring']: F(f'{tag} cursor ring?')
                    if res['tim']: F(f'{tag} Tim outside reviews {res["tim"]}')
                    if errs: F(f'{tag} console {errs[:3]}')
                    for pat in BANNED:
                        m=re.search(pat,res['txt'],re.I)
                        if m: F(f'{tag} banned text {pat!r}: ...{res["txt"][max(0,m.start()-40):m.end()+40]!r}')
                    if '★' in res['txt']: F(f'{tag} star glyph')
                    for s in res['ld']:
                        try:
                            d=json.loads(s)
                            if 'Tim' in json.dumps(d) and False: pass
                        except Exception as ex: F(f'{tag} bad json-ld {ex}')
                    dup=sorted({x for x in res['imgs'] if res['imgs'].count(x)>1})
                    if dup: F(f'{tag} duplicate photos {dup}')
                    if w==390 and rm=='no-preference':
                        await pg.evaluate('scrollTo(0,0)'); await pg.wait_for_timeout(300)
                        await pg.click('.burger'); await pg.wait_for_timeout(400)
                        if not await pg.evaluate("!document.querySelector('#mnav').hidden&&document.querySelector('#mnav').getBoundingClientRect().height>300"): F(f'{tag} menu not opening')
                        await pg.click('.burger'); await pg.wait_for_timeout(300)
                        await pg.evaluate('scrollTo(0,1200)'); await pg.wait_for_timeout(600)
                        if not await pg.evaluate("document.querySelector('.mbar').classList.contains('show')"): F(f'{tag} mbar not shown')
                    if n=='gallery' and rm=='no-preference':
                        await pg.evaluate('scrollTo(0,0)')
                        await pg.click('.gf [data-f=pool]'); await pg.wait_for_timeout(200)
                        vis=await pg.evaluate("[...document.querySelectorAll('.gmas .gi')].filter(m=>!m.hidden).length")
                        exp=await pg.evaluate("+document.querySelector('.gf [data-f=pool] i').textContent")
                        if vis!=exp: F(f'{tag} filter {vis}!={exp}')
                        await pg.click('.gmas .gi:not([hidden]) >> nth=2'); await pg.wait_for_timeout(900)
                        ok=await pg.evaluate("(()=>{const i=document.querySelector('#tlbimg');return !document.querySelector('.tlb').hidden&&i.complete&&i.naturalWidth>0})()")
                        if not ok: F(f'{tag} lightbox')
                        await pg.keyboard.press('ArrowRight'); await pg.wait_for_timeout(300); await pg.keyboard.press('Escape')
                        if not await pg.evaluate("document.querySelector('.tlb').hidden"): F(f'{tag} lightbox close')
                    if n=='patios-outdoor-kitchens':
                        await pg.click('[data-p=basket]'); await pg.click('[data-b=trav]'); await pg.wait_for_timeout(300)
                        lab=await pg.get_attribute('#studio','aria-label'); cnt=await pg.evaluate("document.querySelectorAll('#studio rect.pv').length")
                        if 'Basketweave' not in lab or 'Travertine' not in lab or cnt<30: F(f'{tag} studio {lab} {cnt}')
                        await pg.click('.tgl:has(#st-diag)'); await pg.wait_for_timeout(200)
                        if '45' not in await pg.get_attribute('#studio','aria-label'): F(f'{tag} studio diag')
                    if n=='contact':
                        await pg.click('.ck:has(input[value="Pool deck"])'); await pg.select_option('select[name=size]',index=2)
                        t=await pg.inner_text('#sum')
                        if 'pool deck' not in t.lower() or 'medium' not in t.lower(): F(f'{tag} estimate summary {t!r}')
                        st=await pg.inner_text('.ct-card .status')
                        if not re.search(r'Open now|Closed',st): F(f'{tag} status {st!r}')
                    if n=='index' and rm=='no-preference':
                        await pg.evaluate('scrollTo(0,0)')
                        lay=await pg.evaluate("(()=>{const l=document.querySelector('.lay');const r=l.getBoundingClientRect();return [r.width,r.height]})()")
                        if lay[0]<200: F(f'{tag} lay size {lay}')
                    print(tag,'ok',len(res['imgs']),'imgs',flush=True)
                    await pg.close()
                await ctx.close()
        await b.close()
asyncio.run(main())
print('FAILS',len(fails))
