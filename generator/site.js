(()=>{
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const HOURS=[[420,1020],[420,1020],[420,1020],[420,1020],[420,1020],[420,1020],null];// Mon..Sun
const DN=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'];
const fmt=m=>{let h=Math.floor(m/60),mm=m%60,ap=h>=12?'PM':'AM';h=h%12||12;return mm?`${h}:${String(mm).padStart(2,'0')} ${ap}`:`${h} ${ap}`};
function nowFL(){const p=new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',weekday:'short',hour:'numeric',minute:'numeric',hourCycle:'h23'}).formatToParts(new Date());const g=t=>p.find(x=>x.type===t).value;const wd=['Mon','Tue','Wed','Thu','Fri','Sat','Sun'].indexOf(g('weekday'));return{d:wd,m:(+g('hour')%24)*60+(+g('minute'))}}
function status(){const n=nowFL(),t=HOURS[n.d];let open=t&&n.m>=t[0]&&n.m<t[1],txt;
 if(open)txt=`Open now · until ${fmt(t[1])}`;else{let k=0,d=n.d;if(t&&n.m<t[0]){txt=`Closed · opens today at ${fmt(t[0])}`}else{do{d=(d+1)%7;k++}while(!HOURS[d]&&k<8);txt=`Closed · opens ${k===1?'tomorrow':DN[d]} at ${fmt(HOURS[d][0])}`}}
 $$('.status').forEach(s=>{s.classList.toggle('open',!!open);s.classList.toggle('closed',!open);$('.st-t',s).textContent=txt});
 $$('.hrs li').forEach(li=>li.classList.toggle('today',+li.dataset.d===n.d));
 const sa=$('.sunarc');if(sa){const sun=$('.sa-sun',sa);let f;if(t){f=(n.m-t[0])/(t[1]-t[0])}else f=-1;const night=!(f>=0&&f<=1);sa.classList.toggle('night',night);const fc=night?(f>1?1:0):f;const a=Math.PI*(1-fc);const x=160+140*Math.cos(a),y=160-140*Math.sin(a);sun.setAttribute('transform',night?'translate(160 70)':`translate(${x.toFixed(1)} ${y.toFixed(1)})`);sa.style.setProperty('--sa',night?(f>1?1:0):fc.toFixed(3))}
}
status();setInterval(status,60000);
// intro (home only, once per session)
const intro=$('.intro');
if(intro){let seen=false;try{seen=sessionStorage.getItem('npIntro')}catch(e){}
 if(!seen&&!RM){document.documentElement.classList.add('js-intro');document.body.classList.add('js-intro');const g=$('.in-grid',intro);const c=innerWidth<700?4:10,r=Math.ceil(c*2*innerHeight/innerWidth);g.style.setProperty('--c',c);
  for(let i=0;i<c*r;i++){const t=document.createElement('i');const x=i%c,y=Math.floor(i/c);t.style.transitionDelay=((x+y)*45)+'ms';t.style.setProperty('--r',((x+y)%2?-1:1)*(6+(i%5)*3)+'deg');g.appendChild(t)}
  let done=false;const end=()=>{if(done)return;done=true;try{sessionStorage.setItem('npIntro','1')}catch(e){}intro.classList.add('out');setTimeout(()=>{intro.remove();document.body.classList.remove('js-intro');document.documentElement.classList.remove('js-intro')},1300);kick()};
  setTimeout(end,1500);intro.addEventListener('click',end);addEventListener('keydown',e=>{if(e.key==='Escape')end()},{once:true})}
 else{intro.remove();kick()}}else kick();
function kick(){$$('.split').forEach(s=>requestAnimationFrame(()=>s.classList.add('in')));startLay()}
// reveals
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px',threshold:.08});
$$('[data-r],.lystack').forEach(el=>RM?el.classList.add('in'):io.observe(el));
// counters
const cio=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;cio.unobserve(e.target);const el=e.target,v=+el.dataset.v,dec=+(el.dataset.dec||0);if(RM){el.textContent=v.toFixed(dec);return}const t0=performance.now(),D=1600;const step=t=>{const k=Math.min(1,(t-t0)/D),q=1-Math.pow(1-k,3);el.textContent=(v*q).toFixed(dec);if(k<1)requestAnimationFrame(step);else el.textContent=v.toFixed(dec)};el.textContent=(0).toFixed(dec);requestAnimationFrame(step)}),{threshold:.3});
$$('[data-v]').forEach(el=>cio.observe(el));
// scroll vars
const prog=$('.prog'),mbar=$('.mbar');const pEls=$$('.hb-pat,.bgword,.cb-words');const path=$('.path-sec');
function onScroll(){const h=document.documentElement.scrollHeight-innerHeight;prog.style.setProperty('--sp',h>0?(scrollY/h).toFixed(4):0);
 if(mbar)mbar.classList.toggle('show',scrollY>innerHeight*.6);
 pEls.forEach(el=>{const r=el.parentElement.getBoundingClientRect();const p=(innerHeight-r.top)/(innerHeight+r.height);el.style.setProperty('--p',Math.max(0,Math.min(1,p)).toFixed(3))});
 if(path){const r=path.getBoundingClientRect();const p=(innerHeight*.7-r.top)/r.height;path.style.setProperty('--pp',Math.max(0,Math.min(1,p)).toFixed(3))}}
if(!RM){addEventListener('scroll',onScroll,{passive:true});}onScroll();if(RM&&path)path.style.setProperty('--pp',1);
// nav
const bg=$('.burger'),mn=$('#mnav');
if(bg){bg.addEventListener('click',()=>{const o=bg.getAttribute('aria-expanded')==='true';bg.setAttribute('aria-expanded',!o);bg.setAttribute('aria-label',o?'Open menu':'Close menu');mn.hidden=o;document.body.style.overflow=o?'':'hidden';if(!o)$('a',mn).focus()});
 addEventListener('keydown',e=>{if(e.key==='Escape'&&!mn.hidden){bg.click();bg.focus()}})}
// demo pill
const dm=$('.demo button');if(dm)dm.addEventListener('click',()=>dm.parentElement.remove());
// tilt + magnetic (desktop pointer only)
if(!RM&&matchMedia('(hover:hover) and (pointer:fine)').matches){
 $$('.tilt').forEach(el=>{el.addEventListener('pointermove',e=>{const r=el.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;el.style.transform=`perspective(900px) rotateY(${x*6}deg) rotateX(${-y*6}deg)`});el.addEventListener('pointerleave',()=>el.style.transform='')});
 $$('.mag').forEach(el=>{el.addEventListener('pointermove',e=>{const r=el.getBoundingClientRect();el.style.transform=`translate(${(e.clientX-r.left-r.width/2)*.18}px,${(e.clientY-r.top-r.height/2)*.25}px)`});el.addEventListener('pointerleave',()=>el.style.transform='')})}
// tile-lay hero
function startLay(){const lay=$('.lay');if(!lay||RM)return;const imgs=lay.dataset.imgs.split(' '),caps=lay.dataset.caps.split('|'),cap=$('.hv-cap');const C=5,R=innerWidth<900?6:8;let idx=0;const base=$('.lay-base',lay);
 imgs.slice(1).forEach(u=>{const i=new Image();i.src=u});
 function build(u,order){const L=document.createElement('div');L.className='lay-l';L.setAttribute('aria-hidden','true');const W=lay.clientWidth,H=lay.clientHeight,s=Math.max(W/1500,H/2000),bw=1500*s,bh=2000*s,ox=(W-bw)/2,oy=(H-bh)/2;const tw=W/C,th=H/R;
  for(let r=0;r<R;r++){const off=r%2?-tw/2:0;for(let c=0;c<=C;c++){let x=c*tw+off,w=tw;if(x<0){w+=x;x=0}if(x+w>W)w=W-x;if(w<=0.5)continue;const t=document.createElement('span');t.className='lay-t';const y=r*th;
   t.style.cssText=`left:${x}px;top:${y}px;width:${w+.6}px;height:${th+.6}px;background-image:url(${u});background-size:${bw}px ${bh}px;background-position:${ox-x}px ${oy-y}px;--rt:${((r+c)%2?-1:1)*3}deg`;
   const d=order===0?(r+c)*55:order===1?((R-r)+c)*55:(Math.abs(r-R/2)+Math.abs(c-C/2))*70;t.style.transitionDelay=d+'ms';L.appendChild(t)}}
  lay.appendChild(L);return L}
 function next(){idx=(idx+1)%imgs.length;const L=build(imgs[idx],idx%3);requestAnimationFrame(()=>requestAnimationFrame(()=>L.classList.add('go')));const k=idx;setTimeout(()=>{L.classList.add('set');setTimeout(()=>{base.removeAttribute('srcset');base.src=imgs[k];base.alt=caps[k];L.remove()},1100);if(cap)cap.textContent=caps[k]},1500)}
 let timer=null;const vis=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting&&!timer)timer=setInterval(()=>{if(!document.hidden)next()},5200);else if(!e.isIntersecting&&timer){clearInterval(timer);timer=null}})});vis.observe(lay);
 // first: lay the first image in
 lay.classList.add('pre');const L0=build(imgs[0],2);requestAnimationFrame(()=>requestAnimationFrame(()=>L0.classList.add('go')));setTimeout(()=>{L0.classList.add('set');lay.classList.remove('pre');setTimeout(()=>L0.remove(),1300)},1500)}
// carousel
$$('.rc').forEach(rc=>{const t=$('.rc-t',rc),s=$$('.rc-s',rc),d=$$('.rc-d',rc);let i=0,pause=false;const go=k=>{i=(k+s.length)%s.length;t.style.transform=`translateX(${-100*i}%)`;d.forEach((x,j)=>x.setAttribute('aria-current',j===i));s.forEach((x,j)=>x.setAttribute('aria-hidden',j!==i))};
 $('.rc-p',rc).onclick=()=>go(i-1);$('.rc-n',rc).onclick=()=>go(i+1);d.forEach((x,j)=>x.onclick=()=>go(j));
 rc.addEventListener('mouseenter',()=>pause=true);rc.addEventListener('mouseleave',()=>pause=false);rc.addEventListener('focusin',()=>pause=true);rc.addEventListener('focusout',()=>pause=false);
 let sx=null;rc.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true});rc.addEventListener('touchend',e=>{if(sx===null)return;const dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>40)go(i+(dx<0?1:-1));sx=null});
 go(0);if(!RM)setInterval(()=>{if(!pause&&!document.hidden)go(i+1)},6500)});
// compare
$$('.cmp').forEach(c=>{const r=$('.cmp-r',c);const set=v=>c.style.setProperty('--x',v+'%');r.addEventListener('input',()=>set(r.value));
 if(!RM){const o=new IntersectionObserver(es=>{if(es[0].isIntersecting){o.disconnect();let t0=null;const a=t=>{t0??=t;const k=(t-t0)/1600;if(k>1){set(r.value);return}set((52+Math.sin(k*Math.PI*2)*18).toFixed(1));requestAnimationFrame(a)};requestAnimationFrame(a)}},{threshold:.5});o.observe(c)}});
// strips drag
$$('.strip').forEach(s=>{let down=false,sx,sl,moved=false;s.addEventListener('pointerdown',e=>{if(e.pointerType!=='mouse')return;down=true;moved=false;sx=e.clientX;sl=s.scrollLeft});addEventListener('pointermove',e=>{if(!down)return;const dx=e.clientX-sx;if(Math.abs(dx)>5){moved=true;s.classList.add('drag')}s.scrollLeft=sl-dx});addEventListener('pointerup',()=>{down=false;s.classList.remove('drag')});s.addEventListener('click',e=>{if(moved){e.preventDefault();e.stopPropagation();moved=false}},true)});
// lightbox
const tlb=$('.tlb');let list=[],li=0,lastF=null;
function show(k){li=(k+list.length)%list.length;const b=list[li];const im=$('#tlbimg');im.src=b.dataset.full;im.alt=b.dataset.cap;$('figcaption',tlb).textContent=b.dataset.cap+`  ·  ${li+1} / ${list.length}`}
$$('.gi').forEach(b=>b.addEventListener('click',()=>{const box=b.closest('.gmas,.strip')||document;list=$$('.gi',box).filter(x=>!x.hidden);lastF=b;show(list.indexOf(b));tlb.hidden=false;document.body.style.overflow='hidden';$('.tlb-x').focus()}));
function closeT(){tlb.hidden=true;document.body.style.overflow='';$('#tlbimg').removeAttribute('src');lastF&&lastF.focus()}
if(tlb){$('.tlb-x').onclick=closeT;$('.tlb-p').onclick=()=>show(li-1);$('.tlb-n').onclick=()=>show(li+1);tlb.addEventListener('click',e=>{if(e.target===tlb)closeT()});
 addEventListener('keydown',e=>{if(tlb.hidden)return;if(e.key==='Escape')closeT();if(e.key==='ArrowLeft')show(li-1);if(e.key==='ArrowRight')show(li+1);if(e.key==='Tab'){const f=$$('button',tlb);const a=f.indexOf(document.activeElement);e.preventDefault();f[(a+(e.shiftKey?-1:1)+f.length)%f.length].focus()}});
 let sx=null;tlb.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true});tlb.addEventListener('touchend',e=>{if(sx===null)return;const dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>40)show(li+(dx<0?1:-1));sx=null})}
// gallery filter
const gf=$('.gf');if(gf){const bs=$$('button',gf);const apply=b=>{bs.forEach(x=>x.setAttribute('aria-selected',x===b));const f=b.dataset.f;$$('.gmas .gi').forEach(g=>{g.hidden=!(f==='all'||g.dataset.tags.split(' ').includes(f))})};
 bs.forEach((b,i)=>{b.onclick=()=>apply(b);b.onkeydown=e=>{if(e.key==='ArrowRight'||e.key==='ArrowLeft'){const n=bs[(i+(e.key==='ArrowRight'?1:-1)+bs.length)%bs.length];n.focus();apply(n)}}})}
// pattern studio
const sv=$('#studio');
if(sv){const NS='http://www.w3.org/2000/svg';const BL={trav:['#efe5d2','#e2d6c0','#d8cdb7','#ebdcc4','#cfc4ae','#f3ebdc'],char:['#9a978d','#7d7a72','#5e5c56','#b1ada2','#46453f','#8c887e'],brick:['#b9603a','#9c4b2e','#c9784a','#5e463c','#a3573a','#7d3d29'],sand:['#d9c39b','#c4a77c','#b08f66','#e3d3b2','#9d7c58','#cbb38c']};
 const NAMES={running:'Running bond',herring:'Herringbone',basket:'Basketweave',stack:'Stack bond',ashlar:'Random ashlar',trav:'Travertine silver',char:'Charcoal blend',brick:'Old brick',sand:'Coastal sand'};
 let st={p:'herring',b:'brick',border:true,diag:false};
 function rng(s){return()=>{s=(s*16807)%2147483647;return s/2147483647}}
 function draw(){const R=rng(7),cols=BL[st.b];const U=28,J=3;let out=[];const W=600,H=440;const ext=st.diag?500:0;
  const add=(x,y,w,h)=>{out.push([x,y,w,h])};
  const X0=-ext,Y0=-ext,X1=W+ext,Y1=H+ext;
  if(st.p==='running'){for(let y=Y0,r=0;y<Y1;y+=U,r++)for(let x=X0-(r%2?U:0);x<X1;x+=2*U)add(x,y,2*U,U)}
  else if(st.p==='stack'){const S=2*U;for(let y=Y0;y<Y1;y+=S)for(let x=X0;x<X1;x+=S)add(x,y,S,S)}
  else if(st.p==='basket'){const S=2*U;for(let y=Y0,j=0;y<Y1;y+=S,j++)for(let x=X0,i=0;x<X1;x+=S,i++){if((i+j)%2){add(x,y,S,U);add(x,y+U,S,U)}else{add(x,y,U,S);add(x+U,y,U,S)}}}
  else if(st.p==='herring'){const u=U*.9;const n0=Math.floor(X0/u)-4,n1=Math.ceil(X1/u)+4,m0=Math.floor(Y0/u)-4,m1=Math.ceil(Y1/u)+4;for(let gx=n0;gx<n1;gx++)for(let gy=m0;gy<m1;gy++){const k=((gx-gy)%4+4)%4;if(k===0)add(gx*u,gy*u,2*u,u);else if(k===3)add(gx*u,gy*u,u,2*u)}}
  else{let y=Y0;while(y<Y1){const h=[2,3][Math.floor(R()*2)]*U;let x=X0-R()*U*2;while(x<X1){const w=[2,3,4][Math.floor(R()*3)]*U;if(h===3*U&&R()<.35){add(x,y,w,1.5*U);add(x,y+1.5*U,w,1.5*U)}else add(x,y,w,h);x+=w}y+=h}}
  let g=`<rect width="${W}" height="${H}" fill="#2a2620"/>`;const inner=out.map(([x,y,w,h],i)=>`<rect class="pv" x="${(x+J/2).toFixed(1)}" y="${(y+J/2).toFixed(1)}" width="${(w-J).toFixed(1)}" height="${(h-J).toFixed(1)}" rx="2.5" fill="${cols[Math.floor(R()*cols.length)]}" style="transition-delay:${Math.min(600,((x+y+ext*2)/3)|0)}ms"/>`).join('');
  const rot=st.diag?`transform="rotate(45 ${W/2} ${H/2})"`:'';
  const bw=st.border?2*U:0;
  g+=`<defs><clipPath id="stc"><rect x="${bw}" y="${bw}" width="${W-2*bw}" height="${H-2*bw}"/></clipPath><linearGradient id="sth" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".25"/></linearGradient></defs><g clip-path="url(#stc)"><g ${rot}>${inner}</g></g>`;
  if(st.border){const bc=st.b==='brick'?BL.char:st.b==='char'?BL.trav:st.b==='trav'?BL.char:BL.brick;let b='';const L=2*U;for(let x=0;x<W;x+=U)b+=`<rect x="${x+J/2}" y="${J/2}" width="${U-J}" height="${L-J}" rx="2.5" fill="${bc[(x/U|0)%bc.length]}"/><rect x="${x+J/2}" y="${H-L+J/2}" width="${U-J}" height="${L-J}" rx="2.5" fill="${bc[(x/U+3|0)%bc.length]}"/>`;for(let y=L;y<H-L;y+=U)b+=`<rect x="${J/2}" y="${y+J/2}" width="${L-J}" height="${U-J}" rx="2.5" fill="${bc[(y/U|0)%bc.length]}"/><rect x="${W-L+J/2}" y="${y+J/2}" width="${L-J}" height="${U-J}" rx="2.5" fill="${bc[(y/U+2|0)%bc.length]}"/>`;g+=b}
  g+=`<rect width="${W}" height="${H}" fill="url(#sth)" pointer-events="none"/>`;
  sv.innerHTML=g;const lab=`${NAMES[st.p]} · ${NAMES[st.b]}${st.diag?' · 45°':''}${st.border?' · border':''}`;$('.st-name').innerHTML=lab.replace(/^([^·]+)/,'<b>$1</b>');sv.setAttribute('aria-label','Paver pattern preview: '+lab);
  if(!RM){sv.classList.add('re');requestAnimationFrame(()=>requestAnimationFrame(()=>sv.classList.remove('re')))}}
 const radios=(sel,key)=>{const bs=$$(sel);bs.forEach((b,i)=>{b.tabIndex=b.getAttribute('aria-checked')==='true'?0:-1;const pick=()=>{bs.forEach(x=>{x.setAttribute('aria-checked',x===b);x.tabIndex=x===b?0:-1});st[key]=b.dataset[key];draw()};b.onclick=pick;b.onkeydown=e=>{if(['ArrowRight','ArrowDown','ArrowLeft','ArrowUp'].includes(e.key)){e.preventDefault();const n=bs[(i+(/Right|Down/.test(e.key)?1:-1)+bs.length)%bs.length];n.focus();n.click()}}})};
 radios('[data-p]','p');radios('[data-b]','b');$('#st-border').onchange=e=>{st.border=e.target.checked;draw()};$('#st-diag').onchange=e=>{st.diag=e.target.checked;draw()};draw();window._studio=st}
// estimate summary
const est=$('.est');if(est){const sum=$('#sum');const upd=()=>{const t=$$('input[name=t]:checked',est).map(x=>x.value);const sz=est.elements.size.value,wh=est.elements.when.value,m=est.elements.msg.value.trim();
 if(!t.length&&!sz&&!wh&&!m){sum.textContent='Pick a project type to start.';return}
 sum.textContent=`Hi, I’m calling about ${t.length?t.join(', ').toLowerCase():'a hardscape project'}${sz?`. Size: ${sz.toLowerCase()}`:''}${wh?`. Timing: ${wh.toLowerCase()}`:''}${m?`. Notes: ${m}`:''}.`};
 est.addEventListener('input',upd);est.addEventListener('change',upd);
 $('#copysum').onclick=async()=>{const b=$('#copysum span');try{await navigator.clipboard.writeText(sum.textContent);b.textContent='Copied'}catch(e){b.textContent='Select the text to copy'}setTimeout(()=>b.textContent='Copy summary',2000)}}
})();
