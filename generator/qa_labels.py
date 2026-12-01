#!/usr/bin/env python3
"""QA gate: fail if any built page shows source labels or caveats.
A demo must read like the finished client site. usage: python3 qa_labels.py <site_dir>"""
import re,sys,glob,os,html
BAD=r"""from their (own )?(web)?site|from (the|their|our) (old |archived )?(web)?site\b|their (own )?website (says|lists|states)|
\bper (google|facebook|yelp|bbb|the business card|their|our flyer|our website|the store|the shop|the owner|a review|one review|reviews?)\b|
\bon google\b|\bas listed\b|call (us )?to confirm|\bto confirm\b|please confirm|confirm (with|before|current|hours)|unconfirmed|
not (yet )?(verified|confirmed)|isn.t (verified|confirmed)|their own claims?|\bclaims?\b|excerpts?\b|truncated|(?<!-)trimmed|shortened by google|translated .{0,20}by google|
(checked|verified|retrieved|accessed|looked up) (on|as of)\b|date checked|last checked|business card|drafted for review|not reviewed|
for (attorney|owner|client) review|general info(rmation)?,? not|quoted (as written|word for word|verbatim)|word for word|as written|we captured|
google (business )?profile|from google\b|google photo|facebook (page|post)s? (says|lists|shows)|according to|as stated|self-reported|reportedly|
archived|wayback|published menu|(isn.t|not) (published|listed|posted)|google (lists|shows|says|notes)|facebook (lists|shows|says)|from a google review|google reviewer|from public (info|information|sources|records)|as published|published on|summari[sz]ed|demo note|\bsources?\s*:|may differ|might differ|verify (with|before)|check with the (shop|store|office)|in (a|one) (google )?review|
(their|the owner.s|the shop.s|the store.s) reply to|citation|unverified|\bas of (jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]* (\d{1,2}, )?\d{4}|(earlier|older) (google )?photo"""
RX=re.compile(BAD.replace('\n',''),re.I)
OK_BEFORE=re.compile(r'(\d+|reviews?|all|more|us|them|yours|rated|rating|stars?)\s*$',re.I)
def texts(s):
    s=re.sub(r'<style.*?</style>','',s,flags=re.S|re.I)
    out=[]
    for m in re.finditer(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>',s,re.S): out.append(('jsonld',m.group(1)))
    for m in re.finditer(r'''\s(?:alt|title|aria-label|content|placeholder|data-tip|data-cap|data-caption)=("[^"]*"|'[^']*')''',s): out.append(('attr',m.group(1)[1:-1]))
    body=re.sub(r'<script.*?</script>','',s,flags=re.S|re.I)
    body=re.sub(r'<[^>]+>',' ',body)
    out.append(('text',body))
    return out
def check(d):
    bad=[]
    files=sorted(glob.glob(os.path.join(d,'*.html'))+glob.glob(os.path.join(d,'**','*.html'),recursive=True))
    files=[f for f in dict.fromkeys(files) if '/generator/' not in f and '/_generator/' not in f]
    items=[(f,k,t) for f in files for k,t in texts(open(f,errors='ignore').read())]
    for extra in ['llms.txt']:
        p=os.path.join(d,extra)
        if os.path.exists(p): items.append((p,'text',open(p).read()))
    for f,k,t in items:
        t=re.sub(r'\s+',' ',html.unescape(t))
        for m in RX.finditer(t):
            if m.group(0).lower()=='on google' and (OK_BEFORE.search(t[max(0,m.start()-25):m.start()]) or re.match(r'\s*maps',t[m.end():],re.I)): continue
            bad.append(f"{os.path.relpath(f,d)} [{k}] '{m.group(0)}' :: …{t[max(0,m.start()-70):m.end()+70]}…")
    return bad
if __name__=='__main__':
    b=check(sys.argv[1] if len(sys.argv)>1 else '.')
    for x in b: print('LABEL:',x)
    print(f'qa_labels: {len(b)} problem(s)')
    sys.exit(1 if b else 0)
