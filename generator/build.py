"""Static site generator for the North Pavers Hardscape demo. python3 build.py [out_dir]"""
import json, os, shutil, sys, html
from data import *
from photos import P, DESC, TAGS
OUT=sys.argv[1] if len(sys.argv)>1 else '/workspace/northpavers-site'
BASE='https://rgwebd.github.io/northpavers/'
E=html.escape
os.makedirs(OUT,exist_ok=True)
if os.path.exists(f'{OUT}/assets'): shutil.rmtree(f'{OUT}/assets')
shutil.copytree('assets',f'{OUT}/assets')
shutil.copy('site.css',f'{OUT}/assets/site.css'); shutil.copy('site.js',f'{OUT}/assets/site.js')
shutil.copy('assets/brand/favicon.ico',f'{OUT}/favicon.ico')

PAGES=[('index','Home'),('services','Services'),('pool-decks','Pool Decks'),('driveways-walkways','Driveways & Walkways'),('patios-outdoor-kitchens','Patios & Kitchens'),('gallery','Gallery'),('reviews','Reviews'),('about','About'),('contact','Contact')]
NAVL=[p for p in PAGES if p[0]!='index']
SHORT={'driveways-walkways':'Walkways','patios-outdoor-kitchens':'Patios'}
ICON={'phone':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
 'pin':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 10c0 7-9 13-9 13S3 17 3 10a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>',
 'arrow':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 5l7 7-7 7"/></svg>',
 'left':'<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M15 18l-6-6 6-6"/></svg>',
 'right':'<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M9 18l6-6-6-6"/></svg>',
 'copy':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h10"/></svg>'}
SOCICON={'Facebook':'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M14 8h3V4h-3c-2.8 0-4.5 1.8-4.5 4.6V11H7v4h2.5v9h4v-9h3l.5-4h-3.5V8.8c0-.5.3-.8.5-.8z"/></svg>',
 'Instagram':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>',
 'YouTube':'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M23 7.5a3 3 0 0 0-2.1-2.1C19 5 12 5 12 5s-7 0-8.9.4A3 3 0 0 0 1 7.5 31 31 0 0 0 .6 12 31 31 0 0 0 1 16.5a3 3 0 0 0 2.1 2.1C5 19 12 19 12 19s7 0 8.9-.4a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .4-4.5 31 31 0 0 0-.4-4.5zM9.7 15.1V8.9l5.4 3.1z"/></svg>',
 'TikTok':'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M16.6 2h-3.4v13.4a2.9 2.9 0 1 1-2-2.8V9.2a6.3 6.3 0 1 0 5.4 6.2V8.6a8 8 0 0 0 4.4 1.4V6.6a4.6 4.6 0 0 1-4.4-4.6z"/></svg>'}

def srcs(n): return [s for s in (600,1000,1200,1500) if os.path.exists(f'assets/img/{n}-{s}.webp')]
def isrc(n,w=1000):
    s=srcs(n); return f'assets/img/{n}-{w if w in s else s[-1]}.webp'
def img(n,w=1000,cls='',alt=None,lazy=True,sizes='100vw',pos=None):
    alt=E(alt if alt is not None else DESC[n])
    ss=srcs(n); srcset=', '.join(f'assets/img/{n}-{s}.webp {s}w' for s in ss)
    st=f' style="object-position:{pos}"' if pos else ''
    lz=' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    c=f' class="{cls}"' if cls else ''
    return f'<img src="{isrc(n,w)}" srcset="{srcset}" sizes="{sizes}" alt="{alt}"{lz}{st}{c}>'
def stars(v=RATING): return f'<span class="stars" role="img" aria-label="{v} out of 5 stars"><i style="--v:{v}"></i></span>'
DAYN=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
def fmt(m):
    h,mm=divmod(m,60);ap='PM' if h>=12 else 'AM';h=h%12 or 12
    return f'{h}:{mm:02d} {ap}' if mm else f'{h} {ap}'
def hours_html():
    return '<ul class="hrs">'+''.join(f'<li data-d="{d}"><span>{DAYN[d][:3]}</span><span>{"Closed" if not HOURS[d] else fmt(HOURS[d][0])+" – "+fmt(HOURS[d][1])}</span></li>' for d in range(7))+'</ul>'
STATUS='<span class="status" aria-live="polite"><span class="dot"></span><span class="st-t">Mon–Sat 7 AM – 5 PM</span></span>'
def callbtn(cls='',label=None):
    return f'<a class="btn call mag {cls}" href="tel:{TEL}">{ICON["phone"]}<span>{E(label or "Call "+PHONE)}</span></a>'
def dirbtn(cls='ghost'):
    return f'<a class="btn {cls}" href="{DIRECTIONS}" target="_blank" rel="noopener">{ICON["pin"]}<span>Directions</span></a>'
def chip(t): return f'<span class="src">{E(t)}</span>'
def split(t):
    return ' '.join(f'<span class="w"><span>{E(w)}</span></span>' for w in t.split(' '))
def logo_tile(cls=''): return f'<span class="ltile {cls}"><img src="assets/brand/emblem.webp" alt="" width="361" height="302"></span>'

def schema_biz():
    return {"@context":"https://schema.org","@type":"GeneralContractor","@id":BASE+"#business","name":NAME,
     "alternateName":"North Pavers Hardscaping","description":"Gainesville, Florida paver and hardscape installer: pool decks, walkways, driveways, back patios, outdoor kitchens, retaining walls, landscaping, concrete, deck drains, pressure washing and sanding & sealing. Residential and commercial; also subcontracts for builders.",
     "url":BASE,"telephone":"+1-352-318-4092","image":[BASE+isrc('g15',1500),BASE+isrc('f01',1200)],"logo":BASE+"assets/brand/badge.png",
     "address":{"@type":"PostalAddress","streetAddress":STREET,"addressLocality":CITY,"addressRegion":REGION,"postalCode":ZIP,"addressCountry":"US"},
     "geo":{"@type":"GeoCoordinates","latitude":LAT,"longitude":LNG},"hasMap":GMAPS_PLACE,"slogan":TAGLINE,
     "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"],"opens":"07:00","closes":"17:00"}],
     "aggregateRating":{"@type":"AggregateRating","ratingValue":RATING,"reviewCount":REVIEWS,"bestRating":5},
     "review":[{"@type":"Review","author":{"@type":"Person","name":n},"reviewBody":t,"publisher":{"@type":"Organization","name":"Google"}} for n,t,_ in GREV],
     "knowsAbout":[s[1] for s in SERVICES]+["Pavers","Hardscaping","Travertine pool decks","Fire pits"],
     "hasOfferCatalog":{"@type":"OfferCatalog","name":"Hardscape services","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":s[1],"description":s[2]}} for s in SERVICES]},
     "sameAs":[GMAPS_PLACE]+[u for _,u in SOC]}
def bc(slug,name):
    it=[{"@type":"ListItem","position":1,"name":"Home","item":BASE}]
    if slug!='index': it.append({"@type":"ListItem","position":2,"name":name,"item":BASE+slug+'.html'})
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":it}
def faq(qs): return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in qs]}

def head(slug,title,desc,og='g15',extra=[]):
    url=BASE+('' if slug=='index' else slug+'.html'); t=E(title)
    lds=[schema_biz(),bc(slug,dict(PAGES)[slug])]+extra
    ogimg=f'assets/og/{og}.jpg'
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{url}"><meta name="theme-color" content="#0f2a17">
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{t}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}{ogimg}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{t}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{BASE}{ogimg}">
<link rel="icon" href="favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="assets/brand/icon-32.png"><link rel="apple-touch-icon" href="assets/brand/icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,300..800&family=Instrument+Serif:ital@0;1&family=Figtree:wght@400;500;600;700;800&family=DM+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css">
{"".join('<script type="application/ld+json">'+json.dumps(l,ensure_ascii=False)+'</script>' for l in lds)}
</head>'''

def navbar(slug):
    links=''.join(f'<li><a href="{s}.html"{" aria-current=\"page\"" if s==slug else ""}>{E(SHORT.get(s,n))}</a></li>' for s,n in NAVL)
    ml=''.join(f'<a class="ml" href="{s}.html"{" aria-current=\"page\"" if s==slug else ""}><i>{i:02d}</i>{E(n)}</a>' for i,(s,n) in enumerate([('index','Home')]+NAVL,1))
    return f'''<a href="#main" class="skip">Skip to content</a><div class="prog" aria-hidden="true"></div>
<header class="nav"><div class="wrap"><a class="brand" href="index.html" aria-label="{NAME} home">{logo_tile()}<span class="bw"><b>NORTH PAVERS</b><small>Hardscape · Gainesville FL</small></span></a>
<nav aria-label="Main"><ul class="links">{links}</ul></nav>{callbtn('navcall',PHONE)}
<button class="burger" aria-label="Open menu" aria-expanded="false" aria-controls="mnav"><span></span><span></span><span></span></button></div></header>
<div class="mnav" id="mnav" hidden><div class="mnav-in">{ml}<div class="ctas">{callbtn('xl')}{dirbtn('ghost xl')}</div></div></div>'''

def footer():
    pages=''.join(f'<li><a href="{s}.html">{E(n)}</a></li>' for s,n in PAGES)
    soc=''.join(f'<a class="soc" href="{u}" target="_blank" rel="noopener" aria-label="{n}">{SOCICON[n]}</a>' for n,u in SOC)
    return f'''<footer class="foot"><div class="pavestrip" aria-hidden="true"></div><div class="wrap fgrid">
<div class="fb"><span class="badgecard"><img src="assets/brand/badge.webp" alt="{NAME} logo" width="1330" height="832" loading="lazy"></span><p class="tag">“{TAGLINE}”</p><div class="socs">{soc}</div></div>
<div><h2 class="fh">Pages</h2><ul class="fl">{pages}</ul></div>
<div><h2 class="fh">Visit &amp; call</h2><address><a href="{GMAPS_PLACE}" target="_blank" rel="noopener">{STREET}<br>{CITY}, {REGION} {ZIP}</a><br><a href="tel:{TEL}" class="fphone">{PHONE}</a></address>{STATUS}</div>
<div><h2 class="fh">Hours</h2>{hours_html()}<p class="fine">Hours as listed on Google.</p></div></div>
<div class="wrap fbase"><span>© 2026 {NAME} · Gainesville, Florida</span><span>Design preview by <a href="https://github.com/RGWebD" rel="noopener">RGWebD</a></span></div></footer>
<div class="mbar"><a href="tel:{TEL}" class="mb-call">{ICON["phone"]}<span>Call</span></a><a href="{DIRECTIONS}" target="_blank" rel="noopener">{ICON["pin"]}<span>Directions</span></a><a href="contact.html">{ICON["arrow"]}<span>Estimate</span></a></div>
<div class="demo" role="note"><span>Design preview by RGWebD</span><button aria-label="Dismiss preview note">×</button></div>
<div class="tlb" role="dialog" aria-modal="true" aria-label="Photo viewer" hidden><button class="tlb-x" aria-label="Close">×</button><button class="tlb-p" aria-label="Previous photo">{ICON["left"]}</button><figure><img id="tlbimg" alt=""><figcaption></figcaption></figure><button class="tlb-n" aria-label="Next photo">{ICON["right"]}</button></div>
<script src="assets/site.js" defer></script></body></html>'''

def page(slug,title,desc,body,og='g15',extra=[],cls=''):
    h=head(slug,title,desc,og,extra)+f'<body class="pg-{slug} {cls}">'+navbar(slug)+f'<main id="main">{body}</main>'+footer()
    open(f'{OUT}/{slug}.html','w').write(h)

def phero(kicker,title,lead,photo=None,pos='50% 50%',crumb=None,graphic=None):
    crumb=crumb or kicker
    vis=f'<div class="ph-frame tilt">{img(photo,1500,alt=DESC[photo],lazy=False,sizes="(max-width:900px) 100vw, 44vw",pos=pos)}<span class="ph-grout" aria-hidden="true"></span></div>' if photo else (graphic or '')
    return f'''<section class="phero"><div class="sun" aria-hidden="true"></div><div class="hb-pat" aria-hidden="true"></div><div class="wrap ph-grid">
<div class="ph-copy"><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><span aria-current="page">{E(crumb)}</span></nav>
<p class="kick">{E(kicker)}</p><h1 class="split">{split(title)}</h1><p class="lead">{lead}</p><div class="ctas">{callbtn()}{dirbtn()}</div></div>{vis}</div></section>'''

def ctaband(photo='g23',title='Let’s lay out your yard.',pos='50% 60%'):
    return f'''<section class="cta-band"><div class="cb-bg">{img(photo,1500,alt="",pos=pos)}</div><div class="cb-sun" aria-hidden="true"></div><div class="wrap cb-in" data-r>
<p class="kick">Free estimates · Gainesville, FL</p><h2 class="big">{E(title)}</h2><p>Call the crew about pool decks, walkways, driveways, patios, fire pits and more. Mon–Sat, 7 AM to 5 PM.</p>
<div class="ctas">{callbtn('xl')}{dirbtn('ghost xl')}</div>{STATUS}</div></section>'''

def revcard(n,t,src='Google review',when=''):
    w=f' · {E(when)}' if when else ''
    return f'<figure class="rv"><span class="rv-q" aria-hidden="true">“</span><blockquote class="rq">{E(t)}</blockquote><figcaption><b>{E(n)}</b><span>{E(src)}{w}</span></figcaption></figure>'
def carousel(items,id='rc'):
    slides=''.join(f'<div class="rc-s" role="group" aria-roledescription="slide" aria-label="{i+1} of {len(items)}">{x}</div>' for i,x in enumerate(items))
    dots=''.join(f'<button class="rc-d" aria-label="Show review {i+1}"></button>' for i in range(len(items)))
    return f'<div class="rc" id="{id}" aria-roledescription="carousel" aria-label="Customer reviews"><div class="rc-vp"><div class="rc-t">{slides}</div></div><div class="rc-ctl"><button class="rc-p" aria-label="Previous review">{ICON["left"]}</button><div class="rc-dots">{dots}</div><button class="rc-n" aria-label="Next review">{ICON["right"]}</button></div></div>'

def gal_item(n,cls=''):
    return f'<button class="gi {cls}" data-full="{isrc(n,1500)}" data-cap="{E(DESC[n])}" data-tags="{" ".join(TAGS[n])}" aria-label="View photo: {E(DESC[n])}">{img(n,600,sizes="(max-width:700px) 50vw, 25vw")}</button>'
def strip(ns): return '<div class="strip" tabindex="0" aria-label="Photo strip, scroll sideways">'+''.join(gal_item(n,'st') for n in ns)+'</div>'

def sunarc():
    return f'''<div class="sunarc" aria-label="Today’s hours"><svg viewBox="0 0 320 180" aria-hidden="true"><defs><linearGradient id="sag" x1="0" x2="1"><stop offset="0" stop-color="#f4b63b" stop-opacity=".2"/><stop offset=".5" stop-color="#f4b63b"/><stop offset="1" stop-color="#e8743b" stop-opacity=".3"/></linearGradient></defs>
<path d="M20 160 A140 140 0 0 1 300 160" fill="none" stroke="rgba(239,231,216,.18)" stroke-width="2" stroke-dasharray="3 7"/><path class="sa-done" d="M20 160 A140 140 0 0 1 300 160" fill="none" stroke="url(#sag)" stroke-width="4" stroke-linecap="round" pathLength="1"/>
<line x1="0" y1="160" x2="320" y2="160" stroke="rgba(239,231,216,.35)" stroke-width="1.5"/><text x="20" y="178" text-anchor="middle">7 AM</text><text x="160" y="178" text-anchor="middle">noon</text><text x="300" y="178" text-anchor="middle">5 PM</text>
<g class="sa-sun"><circle r="15" class="sa-glow"/><circle r="9" class="sa-core"/></g></svg><p class="sa-t">{STATUS}</p></div>'''

# ---------------- pattern studio ----------------
def studio():
    pats=[('running','Running bond'),('herring','Herringbone'),('basket','Basketweave'),('stack','Stack bond'),('ashlar','Random ashlar')]
    blends=[('trav','Travertine silver'),('char','Charcoal blend'),('brick','Old brick'),('sand','Coastal sand')]
    pb=''.join(f'<button role="radio" aria-checked="{"true" if i==1 else "false"}" data-p="{k}">{E(n)}</button>' for i,(k,n) in enumerate(pats))
    bb=''.join(f'<button role="radio" aria-checked="{"true" if i==2 else "false"}" data-b="{k}"><i class="sw sw-{k}"></i>{E(n)}</button>' for i,(k,n) in enumerate(blends))
    return f'''<section class="sec studio-sec" id="pattern-studio"><div class="bgword" aria-hidden="true">PATTERN</div><div class="wrap st-grid">
<div class="st-copy" data-r><p class="kick">Pattern studio</p><h2 class="h2">Play with <em>pattern</em> &amp; <em>color</em> before you call.</h2>
<p>Pick a laying pattern and a color blend, add a border course, and turn it on the diagonal. Then call and describe the look you like.</p>
<div class="st-ctl"><p class="st-l" id="stp">Pattern</p><div class="seg" role="radiogroup" aria-labelledby="stp">{pb}</div>
<p class="st-l" id="stb">Color blend</p><div class="seg blends" role="radiogroup" aria-labelledby="stb">{bb}</div>
<div class="tgls"><label class="tgl"><input type="checkbox" id="st-border" checked><span></span>Border course</label><label class="tgl"><input type="checkbox" id="st-diag"><span></span>Lay at 45°</label></div></div>
<p class="fine">Illustration of common paver patterns with colors inspired by their project photos. It isn’t a product catalog, so ask which pavers and colors are available.</p>
<div class="ctas">{callbtn('',"Call about this look")}</div></div>
<div class="st-stage" data-r><svg id="studio" viewBox="0 0 600 440" role="img" aria-label="Paver pattern preview: Herringbone in Old brick with a border course"></svg><p class="st-name" aria-hidden="true"><b>Herringbone</b> · Old brick</p></div></div></section>'''

def layers():
    L=[('seal','Sealer','Optional. Sanding &amp; sealing is one of their services.'),('paver','Pavers','The finished surface, laid in your pattern.'),('joint','Joint sand','Swept into the joints to lock pavers together.'),('bed','Bedding sand','A thin, level bed the pavers sit on.'),('base','Compacted base','Crushed aggregate, compacted in lifts.'),('soil','Compacted soil','The prepared ground underneath.')]
    rows=''.join(f'<li class="ly ly-{k}" style="--i:{i}"><span class="ly-band"></span><span class="ly-tx"><b>{n}</b>{t}</span></li>' for i,(k,n,t) in enumerate(L))
    return f'''<section class="sec layers-sec"><div class="wrap ly-grid"><div data-r><p class="kick">Under the surface</p><h2 class="h2">What’s under a <em>paver</em>?</h2><p>A paver surface is a stack of layers. Each one is placed and compacted before the next goes down. Scroll and watch it build.</p><p class="fine">General illustration of how paver surfaces are built. Every site is different, so ask North Pavers about yours.</p></div>
<ol class="lystack" aria-label="Layers from top to bottom"><li class="ly-edge" aria-hidden="true"><span>Edge restraint</span></li>{rows}</ol></div></section>'''

# ---------------- HOME ----------------
marq=''.join(f'<span class="mq-i"><i aria-hidden="true"></i>{E(s[1])}</span>' for s in SERVICES)
teasers=[('pool-decks.html','f01','Pool Decks','Travertine, pavers, spas and waterfall rockwork.','50% 60%'),('driveways-walkways.html','g02','Driveways & Walkways','Curving front walks, herringbone brick and driveway repairs.','50% 65%'),('patios-outdoor-kitchens.html','g12','Patios & Kitchens','Back patios, porch steps, fire pits and outdoor kitchens.','50% 70%'),('services.html','g03','All 11 services','Walls, drains, concrete, washing, sealing and more.','50% 60%')]
tcards=''.join(f'<a class="tc tilt" href="{h}" data-r style="--d:{i*90}ms"><span class="tc-img">{img(n,1000,sizes="(max-width:700px) 100vw, 25vw",pos=pos)}</span><span class="tc-b"><span class="tc-n">0{i+1}</span><b>{E(t)}</b><span>{E(d)}</span><span class="tc-go">{ICON["arrow"]}</span></span></a>' for i,(h,n,t,d,pos) in enumerate(teasers))
HERO_IMGS=['g15','g07','g05','g12']
home=f'''<div class="intro" aria-hidden="true"><div class="in-grid"></div><div class="in-logo"><span class="badgecard"><img src="assets/brand/badge.webp" alt="" width="1330" height="832"></span><p>Laying it out…</p></div><button class="in-skip" tabindex="-1">Skip</button></div>
<section class="hero"><div class="sun" aria-hidden="true"><i></i></div><div class="hb-pat" aria-hidden="true"></div><div class="wrap hero-grid">
<div class="hero-copy"><p class="kick">Pavers &amp; hardscape · Gainesville, Florida</p>
<h1 class="split hero-h">{split("Pavers, laid right")} <em class="w"><span>under the Florida sun.</span></em></h1>
<p class="lead">Pool decks, walkways, driveways, back patios, fire pits and outdoor kitchens, built for homeowners and builders around Gainesville.</p>
<div class="ctas">{callbtn('xl')}<a class="btn ghost xl" href="gallery.html">{ICON["arrow"]}<span>See the work</span></a></div>
<div class="trust"><a class="tr-rate" href="reviews.html">{stars()}<b>{RATING}</b><span>{REVIEWS} Google reviews</span></a>{STATUS}</div>
<p class="motto"><span>Their motto</span>“{TAGLINE}”</p></div>
<div class="hero-vis"><div class="lay" data-imgs="{" ".join(isrc(n,1000) for n in HERO_IMGS)}" data-caps="{E("|".join(DESC[n] for n in HERO_IMGS))}">{img(HERO_IMGS[0],1000,lazy=False,sizes="(max-width:900px) 100vw, 40vw",cls="lay-base")}</div>
<span class="hv-badge">{logo_tile('lg')}</span><p class="hv-cap" aria-live="off">{E(DESC[HERO_IMGS[0]])}</p></div></div></section>
<div class="mq-wrap"><div class="mq" aria-label="Services"><div class="mq-t">{marq}{marq}</div></div></div>
<section class="sec"><div class="wrap"><div class="sh" data-r><p class="kick">What they build</p><h2 class="h2">From the pool deck <em>to the curb.</em></h2></div><div class="tgrid">{tcards}</div></div></section>
<section class="sec stats-sec"><div class="hb-pat" aria-hidden="true"></div><div class="wrap"><div class="stats">
<div class="stat" data-r><b class="num"><span data-v="4.9" data-dec="1">4.9</span></b>{stars()}<span>Google rating</span></div>
<div class="stat" data-r style="--d:80ms"><b class="num"><span data-v="43">43</span></b><span>Google reviews</span></div>
<div class="stat" data-r style="--d:160ms"><b class="num"><span data-v="11">11</span></b><span>Hardscape services</span></div>
<div class="stat" data-r style="--d:240ms"><b class="num"><span data-v="6">6</span></b><span>Days a week, 7 AM – 5 PM</span></div></div>
<div class="attrs" data-r><span>Identifies as women-owned</span><span>Latino-owned</span><span>Residential &amp; commercial</span><span>Subcontracts for builders</span>{chip("Google & Facebook listings")}</div></div></section>
<section class="sec sk-sec"><div class="wrap sk-grid"><div class="sk-copy" data-r><p class="kick">Drag the handle</p><h2 class="h2">Every path starts <em>as a line.</em></h2><p>A curving walkway sweeps up to a new farmhouse’s front door. Drag to see a line sketch of the same photo, then the finished pavers.</p><p class="fine">The sketch is an effect made from the same photo. It’s not a real before and after.</p><a class="btn ghost" href="driveways-walkways.html">{ICON["arrow"]}<span>Driveways &amp; walkways</span></a></div>
<div class="cmp" data-r style="--x:52%"><div class="cmp-a">{img("g02",1000,sizes="(max-width:900px) 100vw, 46vw")}</div><div class="cmp-b"><img src="assets/img/sketch-g02-1000.webp" alt="Line sketch made from the same walkway photo" loading="lazy" decoding="async"></div><span class="cmp-l cmp-l1">Sketch</span><span class="cmp-l cmp-l2">Finished</span><input class="cmp-r" type="range" min="0" max="100" value="52" aria-label="Compare the sketch and the finished walkway"><span class="cmp-h" aria-hidden="true"></span></div></div></section>
<section class="sec rev-sec"><div class="wrap rv-grid"><div class="rv-side" data-r><p class="kick">Google reviews</p><p class="rv-big"><span data-v="4.9" data-dec="1">4.9</span></p>{stars()}<p>from {REVIEWS} reviews on Google</p><a class="btn ghost" href="reviews.html">{ICON["arrow"]}<span>Read reviews</span></a></div>
{carousel([revcard(n,t,'Google review',w) for n,t,w in GREV[:5]])}</div></section>
{ctaband('g23','Let’s lay out your yard.')}'''
page('index',f'{NAME} | Pavers, Pool Decks & Patios in Gainesville, FL','North Pavers Hardscape installs pool decks, walkways, driveways, back patios, fire pits, outdoor kitchens and retaining walls in Gainesville, FL. 4.9 stars on Google. Call (352) 318-4092.',home,og='g15',cls='home')

# ---------------- SERVICES ----------------
SVC_PH={'pool-decks':'g01','walkways':'g17','back-patios':'g12','retaining-walls':'f05','landscaping':'g07','driveways':None,'outdoor-kitchens':None,'concrete':None,'deck-drains':None,'pressure-washing':None,'sanding-sealing':None}
SVC_SRC={'pool-decks':'Their website · reviews','walkways':'Their website · reviews','driveways':'Their website · reviews','back-patios':'Their website · reviews','outdoor-kitchens':'Their website','retaining-walls':'Their website · Google topics','landscaping':'Their website · reviews','concrete':'Their website · reviews','deck-drains':'Their website','pressure-washing':'Their website','sanding-sealing':'Their website'}
MOTIF={'driveways':'running','outdoor-kitchens':'stack','concrete':'conc','deck-drains':'drain','pressure-washing':'wash','sanding-sealing':'seal'}
sv=''
for i,(k,n,d,h) in enumerate(SERVICES):
    ph=SVC_PH.get(k)
    vis=f'<div class="sv-img">{img(ph,1000,sizes="(max-width:900px) 100vw, 40vw",pos="50% 62%")}</div>' if ph else f'<div class="sv-img sv-motif m-{MOTIF[k]}" aria-hidden="true"><span>{E(n)}</span></div>'
    more=f'<a class="lnk" href="{h}">See {E(n.lower())} {ICON["arrow"]}</a>' if not h.startswith('services') else ''
    sv+=f'<article class="sv" id="{k}" data-r><span class="sv-n">{i+1:02d}</span>{vis}<div class="sv-b"><h3>{E(n)}</h3><p>{E(d)}</p>{chip(SVC_SRC[k])}{more}</div></article>'
jump=''.join(f'<a href="#{k}">{E(n)}</a>' for k,n,_,_ in SERVICES)
svc=phero('Services','Eleven ways to finish a Florida yard.',f'Everything North Pavers lists, from pool decks to pressure washing. They’re paver specialists for residential and commercial projects, and they also subcontract for builders.','g08','50% 70%')+f'''
<section class="sec"><div class="wrap"><nav class="jump" aria-label="Jump to a service">{jump}</nav><div class="svs">{sv}</div></div></section>
{layers()}
<section class="sec why-sec"><div class="wrap"><div class="sh" data-r><p class="kick">From their website</p><h2 class="h2">What they <em>stand for.</em></h2></div><div class="why">
<div class="wy" data-r><b>Qualified, expert team</b><p>Reviewers keep mentioning a hardworking, experienced, professional crew.</p></div>
<div class="wy" data-r style="--d:80ms"><b>On-time delivery</b><p>“They worked steady with no delays,” one pool owner wrote on Google.</p></div>
<div class="wy" data-r style="--d:160ms"><b>Workmanship quality</b><p>“Amazing work down to every detail,” another Google reviewer said.</p></div>
<div class="wy" data-r style="--d:240ms"><b>Transparent pricing</b><p>Fair pricing is one of the topics Google pulls from their reviews. No prices are published, so call for an estimate.</p></div></div></div></section>
{ctaband('g13','Pick a service. Call the crew.','50% 55%')}'''
FAQ_SVC=[('What services does North Pavers Hardscape offer?','Pool decks, walkways, driveways, back patios, outdoor kitchens, retaining walls, landscaping, concrete, deck drains, pressure washing, and sanding & sealing.'),
 ('Where is North Pavers Hardscape located?',f'{ADDR}. Call {PHONE}.'),
 ('What are their hours?','Monday through Saturday, 7 AM to 5 PM. Closed Sunday (hours as listed on Google).'),
 ('Do they work with builders?','Yes. Their Facebook page says they work on residential and commercial projects and also subcontract for builders.')]
page('services',f'Hardscape Services in Gainesville, FL | {NAME}','Pool decks, walkways, driveways, back patios, outdoor kitchens, retaining walls, landscaping, concrete, deck drains, pressure washing and sanding & sealing in Gainesville, FL.',svc,og='g08',extra=[faq(FAQ_SVC)])

# ---------------- POOL DECKS ----------------
pool=phero('Pool decks','The pool deck is the whole view.','Travertine and paver decks around new pools and spas, plus rock waterfalls and raised spa walls. Pool decks were one of the specialties on their website.','f01','50% 55%')+f'''
<section class="sec water-sec"><div class="caust" aria-hidden="true"></div><div class="wrap wt-grid"><div class="wt-copy" data-r><p class="kick">New pool? Call them early.</p><h2 class="h2">The deck <em>finishes the pool.</em></h2>
<p>Many of their Google reviews come from new pool owners. North Pavers set the pavers around the new pool, then often took on the walkway, driveway or landscaping too.</p>
<ul class="ticks"><li>Paver and travertine pool decks</li><li>Raised and round spa surrounds</li><li>Rock waterfall stonework</li><li>Deck drains, sanding &amp; sealing</li></ul></div>
<div class="wt-ph" data-r><div class="wt-a tilt">{img("f03",1200,sizes="(max-width:900px) 100vw, 30vw")}</div><div class="wt-b tilt">{img("g18",1000,sizes="(max-width:900px) 60vw, 20vw",pos="50% 60%")}</div></div></div></section>
<section class="sec"><div class="wrap"><div class="sh" data-r><p class="kick">From their projects</p><h2 class="h2">Decks, spas &amp; <em>waterfalls.</em></h2><p class="sub">Drag sideways, or tap a photo to open it.</p></div>{strip(["g15","g05","g01","g04","g16","f02","g14","f04","g19"])}</div></section>
<section class="sec quotes-sec"><div class="wrap q3">{revcard(*GREV[2][:2])}{revcard(*GREV[3][:2])}{revcard(*GREV[1][:2])}</div></section>
{ctaband('g05','Your pool deserves a deck.','50% 70%')}'''
page('pool-decks',f'Pool Decks & Travertine in Gainesville, FL | {NAME}','Paver and travertine pool decks, spa surrounds and rock waterfall stonework in Gainesville, FL by North Pavers Hardscape. 4.9 stars on Google.',pool,og='f01')

# ---------------- DRIVEWAYS & WALKWAYS ----------------
walk=phero('Driveways & walkways','Paths that lead somewhere good.','Front walks, garden paths, herringbone brick and paver driveways, plus repairs on concrete driveways.','g17','50% 70%')+f'''
<section class="sec path-sec"><svg class="path-svg" viewBox="0 0 200 1200" preserveAspectRatio="none" aria-hidden="true"><path class="ps-base" d="M100 0 C 20 200, 180 300, 100 500 S 20 800, 100 1000 S 160 1150, 100 1200"/><path class="ps-draw" pathLength="1" d="M100 0 C 20 200, 180 300, 100 500 S 20 800, 100 1000 S 160 1150, 100 1200"/></svg>
<div class="wrap">
<div class="pathrow" data-r><div class="pr-img tilt">{img("g09",1000,sizes="(max-width:900px) 100vw, 40vw",pos="50% 70%")}</div><div class="pr-b"><p class="kick">Walkways</p><h2 class="h2">Curves, <em>not corners.</em></h2><p>Sweeping walkways through new yards, from the drive to the door or out to a fire pit.</p>{chip("Their website · reviews")}</div></div>
<div class="pathrow rev" data-r><div class="pr-img tilt">{img("g07",1000,sizes="(max-width:900px) 100vw, 40vw",pos="50% 60%")}</div><div class="pr-b"><p class="kick">Brick &amp; herringbone</p><h2 class="h2">Old brick, <em>new life.</em></h2><p>Herringbone brick walks with brick-capped planter borders and seat walls. The pattern locks pavers against each other.</p><a class="lnk" href="patios-outdoor-kitchens.html#pattern-studio">Try herringbone in the pattern studio {ICON["arrow"]}</a></div></div>
<div class="pathrow" data-r><div class="pr-img pr-motif m-running" aria-hidden="true"><span>Driveways</span></div><div class="pr-b"><p class="kick">Driveways</p><h2 class="h2">Driveways &amp; <em>driveway repair.</em></h2><p>Driveways are on their service list. One Google reviewer had North Pavers do all of the paver work around a new pool, plus repairs on their concrete driveway.</p>
<blockquote class="rq mini">“…North Pavers did all of our paver work as well as repairs on our concrete driveway…”<cite>Marisa G., Google review</cite></blockquote>{chip("Their website · reviews")}</div></div></div></section>
<section class="sec"><div class="wrap"><div class="sh" data-r><p class="kick">More paths</p><h2 class="h2">Front walks <em>&amp; garden runs.</em></h2></div>{strip(["g02","g08","g23","g13","g17"])}</div></section>
{ctaband('g13','Walk this way. Call first.','50% 50%')}'''
page('driveways-walkways',f'Paver Driveways & Walkways in Gainesville, FL | {NAME}','Paver walkways, herringbone brick paths, paver driveways and concrete driveway repairs in Gainesville, FL by North Pavers Hardscape.',walk,og='g17')

# ---------------- PATIOS & KITCHENS ----------------
pat=phero('Patios & outdoor kitchens','Back patios built for Florida evenings.','Paver patios off the back porch, wraparound steps, fire pits and outdoor kitchen areas.','g11','50% 75%')+f'''
<section class="sec"><div class="wrap"><div class="bento">
<figure class="bn bn-a tilt" data-r>{img("g12",1000,sizes="(max-width:900px) 100vw, 40vw",pos="50% 70%")}<figcaption>Wraparound steps at a back porch</figcaption></figure>
<div class="bn bn-t" data-r><p class="kick">Back patios</p><h2 class="h2">Room to <em>spread out.</em></h2><p>Patios that turn a back porch into an outdoor room. Their website listed back patios as a specialty.</p></div>
<figure class="bn bn-b tilt" data-r>{img("f09",1000,sizes="(max-width:900px) 100vw, 30vw")}<figcaption>Multi-tone pavers along a screen room</figcaption></figure>
<figure class="bn bn-c tilt" data-r>{img("g10",1000,sizes="(max-width:900px) 100vw, 30vw",pos="50% 75%")}<figcaption>A curved patio wrapping the house</figcaption></figure>
<figure class="bn bn-d tilt" data-r>{img("g06",1000,sizes="(max-width:900px) 100vw, 30vw",pos="50% 70%")}<figcaption>Travertine-look pavers along a lanai</figcaption></figure></div></div></section>
<section class="sec fire-sec"><div class="embers" aria-hidden="true">{"".join(f"<i style='--x:{(i*37)%100}%;--d:{(i*0.7)%6:.1f}s;--s:{4+(i*13)%5}s'></i>" for i in range(18))}</div><div class="wrap fire-grid">
<div data-r><p class="kick">Fire pits</p><h2 class="h2">Gather <em>around the fire.</em></h2><p>Stone-capped fire pits set in river rock, paver pads with a walkway out to them, and fire pits laid into travertine. Fire pits come up again and again in their reviews.</p>
<blockquote class="rq mini">“They did my patio and fire pit I was amazed.”<cite>Yani S., testimonial on their former website</cite></blockquote></div>
<div class="fire-ph"><div class="fp fp1 tilt" data-r>{img("g03",1000,sizes="(max-width:900px) 50vw, 22vw",pos="50% 70%")}</div><div class="fp fp2 tilt" data-r>{img("f07",1000,sizes="(max-width:900px) 50vw, 22vw")}</div></div></div></section>
<section class="sec kitchen-sec"><div class="wrap kt"><div data-r><p class="kick">Outdoor kitchens</p><h2 class="h2">An outdoor kitchen, <em>on a solid base.</em></h2><p>Outdoor kitchens were one of the four specialties on their website, next to pool decks, walkways and back patios. Call to talk through layout and finishes, and ask to see examples.</p>{chip("Their website")}</div>
<div class="kt-motif" aria-hidden="true"><span class="kt-c"></span><span class="kt-g"></span><span class="kt-s"></span></div></div></section>
{studio()}
{ctaband('f10','Pull up a chair out back.','50% 70%')}'''
page('patios-outdoor-kitchens',f'Paver Patios, Fire Pits & Outdoor Kitchens | {NAME}','Back patios, porch steps, fire pits and outdoor kitchens in Gainesville, FL. Try paver patterns and color blends in the pattern studio.',pat,og='g12')

# ---------------- GALLERY ----------------
filters=[('all','All'),('pool','Pool decks'),('walk','Walkways'),('patio','Patios'),('fire','Fire pits'),('stone','Stone & walls')]
fb=''.join(f'<button role="tab" aria-selected="{"true" if k=="all" else "false"}" data-f="{k}">{E(n)}<i>{len(P) if k=="all" else sum(1 for p in P if k in p[2])}</i></button>' for k,n in filters)
order=['f01','g07','g15','g02','g12','f03','g23','g05','g13','g10','g18','g03','g17','f09','g16','g09','f07','g06','g01','g08','f02','g11','g14','f05','g04','f10','g19','f04']
gal_graphic='<div class="ph-graphic" aria-hidden="true"><div class="pg-tiles">'+''.join(f'<i style="--i:{i}"></i>' for i in range(24))+'</div><span class="pg-num">28</span><span class="pg-lab">real project photos</span></div>'
gal=phero('Gallery',f'{len(P)} real projects, tile by tile.','Every photo here comes from North Pavers’ Google and Facebook pages. Filter by type, and tap any photo to view it full size.',graphic=gal_graphic)+f'''
<section class="sec"><div class="wrap"><div class="gf" role="tablist" aria-label="Filter photos">{fb}</div><div class="gmas">{"".join(gal_item(n) for n in order)}</div>
<p class="fine center">Photos from their Google Business Profile and Facebook page. Faces and other companies’ lettering are blurred.</p></div></section>
<section class="cta-band graphic"><div class="cb-words" aria-hidden="true"><span>POOL DECKS</span><span>PATIOS</span><span>WALKWAYS</span></div><div class="wrap cb-in" data-r><p class="kick">Like what you see?</p><h2 class="big">Get yours on the list.</h2><div class="ctas">{callbtn('xl')}{dirbtn('ghost xl')}</div>{STATUS}</div></section>'''
page('gallery',f'Project Gallery | {NAME}, Gainesville FL','28 real photos of pool decks, walkways, patios, fire pits and stonework by North Pavers Hardscape in Gainesville, FL.',gal,og='f01')

# ---------------- REVIEWS ----------------
rv_graphic=f'<div class="ph-graphic rate" aria-hidden="true"><span class="pg-num"><span data-v="4.9" data-dec="1">4.9</span></span>{stars()}<span class="pg-lab">{REVIEWS} Google reviews</span></div>'
topics=''.join(f'<span>{E(t)}</span>' for t in TOPICS)
grid=''.join(revcard(n,t,'Google review',w) for n,t,w in GREV)
wgrid=''.join(revcard(n,t,'Testimonial on their former website') for n,t in WREV)
revs=phero('Reviews','4.9 stars, laid one job at a time.',f'{RATING} stars from {REVIEWS} reviews on Google. These are some of them, quoted word for word.',graphic=rv_graphic)+f'''
<section class="sec"><div class="wrap"><div class="topics" data-r><p class="kick">What reviewers mention most, per Google</p><div>{topics}</div></div>
<div class="rgrid">{grid}</div><p class="center"><a class="btn ghost" href="{GMAPS_PLACE}" target="_blank" rel="noopener">{ICON["arrow"]}<span>Read all {REVIEWS} on Google</span></a></p></div></section>
<section class="sec wrev-sec"><div class="wrap"><div class="sh" data-r><p class="kick">From their former website</p><h2 class="h2">Testimonials they <em>shared.</em></h2></div><div class="q3">{wgrid}</div><p class="fine center">Quoted from a 2025 copy of northpavers.com.</p></div></section>
{ctaband('f02','Be the next five-star yard.','50% 60%')}'''
page('reviews',f'Reviews | {NAME} – 4.9 Stars on Google','North Pavers Hardscape has 4.9 stars from 43 Google reviews. Read what Gainesville homeowners say about their pool decks, patios, fire pits and walkways.',revs,og='f02')

# ---------------- ABOUT ----------------
about=phero('About','A Gainesville crew that lives in the details.','North Pavers Hardscape is a Gainesville paver and hardscape installer. They’re specialists in paver installation for residential and commercial projects, and they also work as a subcontractor for builders.','g14','50% 80%')+f'''
<section class="sec"><div class="wrap ab-grid"><div class="ab-copy" data-r><p class="kick">Who they are</p><h2 class="h2">“North of <em>Florida.”</em></h2>
<p>That’s the slogan from their original website, along with their motto: <strong>“{TAGLINE}”</strong> The crew works from {STREET} in Gainesville, Monday through Saturday.</p>
<p>Their Google reviews describe a hardworking, professional crew with “fantastic attention to detail”. Homeowners say they show up, work steady and finish clean.</p>
<div class="facts"><div><b>Identifies as women-owned</b>{chip("Google listing")}</div><div><b>Latino-owned</b>{chip("Google listing")}</div><div><b>Residential &amp; commercial</b>{chip("Facebook")}</div><div><b>Subcontracts for builders</b>{chip("Facebook")}</div><div><b>Online estimates</b>{chip("Google listing")}</div><div><b>Language assistance</b>{chip("Google listing")}</div><div><b>LGBTQ+ friendly</b>{chip("Google listing")}</div><div><b>Wheelchair-accessible entrance &amp; parking</b>{chip("Google listing")}</div></div></div>
<div class="ab-ph" data-r><div class="ab-a tilt">{img("g09",1000,sizes="(max-width:900px) 100vw, 36vw",pos="50% 60%")}</div><div class="ab-b tilt">{img("f05",1000,sizes="(max-width:900px) 60vw, 18vw")}</div><span class="badgecard ab-badge"><img src="assets/brand/badge.webp" alt="{NAME} logo" width="1330" height="832" loading="lazy"></span></div></div></section>
<section class="sec why-sec"><div class="wrap"><div class="sh" data-r><p class="kick">Find them online</p><h2 class="h2">Follow <em>the work.</em></h2></div><div class="socgrid">{"".join(f'<a class="sg" href="{u}" target="_blank" rel="noopener" data-r>{SOCICON[n]}<b>{n}</b><span>{"@northpavershardscaping" if n!="TikTok" else "@north.pavers.hard"}</span></a>' for n,u in SOC)}</div></div></section>
{ctaband('g17','Meet the crew on your site.','50% 60%')}'''
page('about',f'About | {NAME}, Gainesville FL','North Pavers Hardscape is a Gainesville, FL paver and hardscape installer for residential and commercial projects. Identifies as women-owned and Latino-owned.',about,og='g14')

# ---------------- CONTACT ----------------
types=['Pool deck','Walkway','Driveway','Back patio','Outdoor kitchen','Fire pit','Retaining wall','Landscaping','Concrete','Deck drains','Pressure washing','Sanding & sealing']
tb=''.join(f'<label class="ck"><input type="checkbox" name="t" value="{E(t)}"><span>{E(t)}</span></label>' for t in types)
contact=phero('Contact & estimates','Call for a free estimate.',f'Call <a href="tel:{TEL}">{PHONE}</a> Monday through Saturday, 7 AM to 5 PM. Their original website offered free estimates, and Google lists online estimates. Ask about both when you call.','g23','50% 70%',crumb='Contact')+f'''
<section class="sec"><div class="wrap ct-grid">
<div class="ct-card" data-r><p class="kick">Talk to the crew</p><a class="bigphone" href="tel:{TEL}">{PHONE}</a><div class="ctas">{callbtn()}{dirbtn()}</div>
<address class="ct-addr"><b>{NAME}</b><br>{STREET}<br>{CITY}, {REGION} {ZIP}</address>{sunarc()}{hours_html()}<p class="fine">Hours as listed on Google.</p></div>
<form class="est" data-r onsubmit="return false" aria-labelledby="esth"><p class="kick">Before you call</p><h2 class="h2" id="esth">Jot down your <em>project.</em></h2><p>Check what you’re thinking about and add a few notes. We’ll turn it into a short summary you can read off or copy on the call. Nothing is sent anywhere.</p>
<fieldset><legend>What are you planning?</legend><div class="cks">{tb}</div></fieldset>
<div class="fr"><label>Roughly how big?<select name="size"><option value="">Not sure yet</option><option>Small (a path or a pad)</option><option>Medium (a patio or a pool deck)</option><option>Large (a whole backyard)</option></select></label>
<label>When?<select name="when"><option value="">Flexible</option><option>As soon as possible</option><option>In the next 1–3 months</option><option>Building a new home or pool</option></select></label></div>
<label>Notes<textarea name="msg" rows="3" placeholder="e.g. new pool going in, want travertine around it and a walkway to the driveway"></textarea></label>
<div class="sumbox" aria-live="polite"><p class="sum-l">Your summary</p><p class="sum" id="sum">Pick a project type to start.</p></div>
<div class="ctas"><button type="button" class="btn ghost" id="copysum">{ICON["copy"]}<span>Copy summary</span></button>{callbtn('',"Call "+PHONE)}</div></form></div></section>
<section class="sec map-sec"><div class="wrap"><div class="map" data-r><iframe title="Map showing {NAME} at {ADDR}" src="{MAPEMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe><a class="map-pin" href="{GMAPS_PLACE}" target="_blank" rel="noopener">{ICON["pin"]}<span>{STREET}, {CITY}</span></a></div></div></section>'''
FAQ_CT=[('What is North Pavers Hardscape’s phone number?',PHONE),('What are North Pavers Hardscape’s hours?','Monday through Saturday, 7 AM to 5 PM. Closed Sunday (as listed on Google).'),('Where is North Pavers Hardscape?',ADDR),('Do they offer free estimates?','Their original website advertised free estimates, and their Google listing shows online estimates. Call to confirm.')]
page('contact',f'Contact & Free Estimates | {NAME}, Gainesville FL',f'Call {NAME} at {PHONE} for a paver or hardscape estimate. {ADDR}. Mon–Sat 7 AM–5 PM.',contact,og='g23',extra=[faq(FAQ_CT)])

# ---------------- 404 ----------------
nf=head('index','Page not found | '+NAME,'This page doesn’t exist.').replace('<link rel="stylesheet" href="assets/site.css">','<base href="/northpavers/"><link rel="stylesheet" href="assets/site.css">')+'<body class="pg-404">'+navbar('')+f'''<main id="main"><section class="phero nf"><div class="sun" aria-hidden="true"></div><div class="hb-pat" aria-hidden="true"></div><div class="wrap"><p class="kick">404 · missing paver</p><h1 class="nf-h">This spot<br><em>isn’t laid yet.</em></h1><div class="nf-gap" aria-hidden="true">{"".join("<i></i>" for _ in range(11))}<i class="miss"></i>{"".join("<i></i>" for _ in range(12))}</div><p class="lead">The page you’re after doesn’t exist. Try one of these instead.</p><div class="ctas"><a class="btn call" href="index.html">{ICON["arrow"]}<span>Home</span></a><a class="btn ghost" href="gallery.html"><span>Gallery</span></a><a class="btn ghost" href="contact.html"><span>Contact</span></a></div></div></section></main>'''+footer()
open(f'{OUT}/404.html','w').write(nf)

# ---------------- OG images ----------------
from PIL import Image
os.makedirs(f'{OUT}/assets/og',exist_ok=True)
badge=Image.open('assets/brand/badge.png')
for n in ['g15','g08','f01','g17','g12','f02','g14','g23']:
    im=Image.open(f'assets/img/{n}-{srcs(n)[-1]}.webp').convert('RGB')
    W=1200;H=630;s=max(W/im.width,H/im.height);im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    t=(im.height-H)//2 if im.height>H else 0; t=min(t+int((im.height-H)*.15),im.height-H)
    im=im.crop(((im.width-W)//2,t,(im.width-W)//2+W,t+H)).convert('RGBA')
    card=Image.new('RGBA',(330,230),(246,241,230,245));b=badge.copy();b.thumbnail((300,200),Image.LANCZOS);card.alpha_composite(b,((330-b.width)//2,(230-b.height)//2))
    im.alpha_composite(card,(40,H-270));im.convert('RGB').save(f'{OUT}/assets/og/{n}.jpg',quality=84)

# ---------------- sitemap / robots / llms ----------------
open(f'{OUT}/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{"" if s=="index" else s+".html"}</loc><lastmod>2026-11-30</lastmod></url>' for s,_ in PAGES)+'</urlset>\n')
open(f'{OUT}/robots.txt','w').write(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n')
llms=f'''# {NAME}

> Paver and hardscape installer in Gainesville, Florida. Pool decks, walkways, driveways, back patios, outdoor kitchens, retaining walls, landscaping, concrete, deck drains, pressure washing, and sanding & sealing. Residential and commercial work; also subcontracts for builders. Motto: "{TAGLINE}"

## Contact
- Address: {ADDR}
- Phone: {PHONE}
- Hours (Google): Monday–Saturday 7:00 AM–5:00 PM; Sunday closed
- Google rating: {RATING} from {REVIEWS} reviews
- Google Maps: {GMAPS_PLACE}
{chr(10).join(f"- {n}: {u}" for n,u in SOC)}

## Services
{chr(10).join(f"- {s[1]}: {s[2]}" for s in SERVICES)}

## About
- Specialists in paver installation for residential and commercial projects; also work as subcontractors for builders (Facebook).
- Google listing attributes: identifies as women-owned; Latino-owned; LGBTQ+ friendly; wheelchair-accessible entrance and parking; online estimates; language assistance.
- Their original website (northpavers.com, 2025 copy) advertised free estimates.
- No prices are published.

## Pages
{chr(10).join(f"- [{n}]({BASE}{'' if s=='index' else s+'.html'})" for s,n in PAGES)}
'''
open(f'{OUT}/llms.txt','w').write(llms)
open(f'{OUT}/.nojekyll','w').write('')
print('built',OUT)
