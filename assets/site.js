/* Sri Karpaga Vinayagar Labels: site behaviour (v7) */
(function(){
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const WA='919443326264',MAIL='karpagalabels@gmail.com';
const desk=()=>matchMedia('(min-width:1121px)').matches;

/* main bar: shadow once the utility bar has scrolled away */
const hdr=$('.hdr'),top_=$('.topbar');
if(hdr){const f=()=>hdr.classList.toggle('stuck',scrollY>(top_?top_.offsetHeight:0)+2);f();addEventListener('scroll',f,{passive:true})}

/* mega menus: hover on desktop with a short grace period, click to toggle, Escape closes */
const items=$$('.menu>li.has');
const setOpen=(li,on)=>{li.classList.toggle('open',on);$('button',li).setAttribute('aria-expanded',on)};
const closeAll=except=>items.forEach(li=>{if(li!==except)setOpen(li,false)});
items.forEach(li=>{
  const b=$('button',li);let t;
  b.addEventListener('click',e=>{e.stopPropagation();const on=!li.classList.contains('open');closeAll(li);setOpen(li,on)});
  li.addEventListener('mouseenter',()=>{if(!desk())return;clearTimeout(t);closeAll(li);setOpen(li,true)});
  li.addEventListener('mouseleave',()=>{if(!desk())return;t=setTimeout(()=>setOpen(li,false),160)});
  li.addEventListener('focusout',e=>{if(!li.contains(e.relatedTarget))setOpen(li,false)});
});
document.addEventListener('click',e=>{if(!e.target.closest('.menu>li.has'))closeAll()});
document.addEventListener('keydown',e=>{if(e.key==='Escape'){const o=$('.menu>li.open');closeAll();if(o)$('button',o).focus()}});

/* mobile drawer */
const drawer=$('.drawer'),scrim=$('.scrim'),burger=$('.burger');
if(drawer&&burger){
  const open=on=>{
    document.body.classList.toggle('dopen',on);burger.setAttribute('aria-expanded',on);drawer.setAttribute('aria-hidden',!on);
    if(on){drawer.removeAttribute('inert');setTimeout(()=>$('.dx',drawer).focus(),60)}else{drawer.setAttribute('inert','');burger.focus()}
  };
  drawer.setAttribute('inert','');
  burger.addEventListener('click',()=>open(true));
  $('.dx',drawer).addEventListener('click',()=>open(false));
  if(scrim)scrim.addEventListener('click',()=>open(false));
  document.addEventListener('keydown',e=>{if(e.key==='Escape'&&document.body.classList.contains('dopen'))open(false)});
  $$('a',drawer).forEach(a=>a.addEventListener('click',()=>{if(a.getAttribute('href').startsWith('#'))open(false)}));
  addEventListener('resize',()=>{if(desk()&&document.body.classList.contains('dopen'))open(false)});
  /* accordions */
  $$('.acc>li>button',drawer).forEach(b=>b.addEventListener('click',()=>{
    const li=b.parentElement,on=!li.classList.contains('open');
    $$('.acc>li.open',drawer).forEach(x=>{if(x!==li){x.classList.remove('open');$('button',x).setAttribute('aria-expanded','false')}});
    li.classList.toggle('open',on);b.setAttribute('aria-expanded',on);
  }));
  /* search: filter every link in the drawer by its text */
  const q=$('.dsearch input',drawer),res=$('.dres',drawer),acc=$('.acc',drawer);
  if(q&&res){
    const pool=[];const seen=new Set();
    const tx=e=>e?e.textContent.replace(/\s+/g,' ').trim():'';
    $$('.acc a',drawer).forEach(a=>{const h=a.getAttribute('href');if(seen.has(h))return;seen.add(h);const t=tx($('b',a))||tx(a),d=tx($('small',a));pool.push({h,t,d,k:(t+' '+d).toLowerCase()})});
    $('.dsearch',drawer).addEventListener('submit',e=>{e.preventDefault();const f=$('a',res);if(f)location.href=f.href});
    q.addEventListener('input',()=>{
      const v=q.value.trim().toLowerCase();res.textContent='';
      if(!v){acc.hidden=false;return}
      acc.hidden=true;
      const hits=pool.filter(p=>p.k.includes(v)).slice(0,10);
      if(!hits.length){const li=document.createElement('li');li.className='none';li.textContent='Nothing found. Try "barcode", "jewellery" or "hologram".';res.appendChild(li);return}
      hits.forEach(p=>{const li=document.createElement('li'),a=document.createElement('a'),b=document.createElement('b');a.href=p.h;b.textContent=p.t;a.appendChild(b);if(p.d){const s=document.createElement('small');s.textContent=p.d;a.appendChild(s)}li.appendChild(a);res.appendChild(li)});
    });
  }
}

/* tabs (office / unit) */
$$('[role="tablist"]').forEach(list=>{
  const tabs=$$('[role="tab"]',list);
  const sel=t=>{tabs.forEach(x=>{const on=x===t;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;const p=document.getElementById(x.getAttribute('aria-controls'));if(p)p.hidden=!on})};
  tabs.forEach((t,k)=>{
    t.addEventListener('click',()=>sel(t));
    t.addEventListener('keydown',e=>{let n=null;if(e.key==='ArrowRight')n=tabs[(k+1)%tabs.length];if(e.key==='ArrowLeft')n=tabs[(k-1+tabs.length)%tabs.length];if(e.key==='Home')n=tabs[0];if(e.key==='End')n=tabs[tabs.length-1];if(n){e.preventDefault();sel(n);n.focus()}});
  });
});

/* map loads only when asked */
$$('.mapbox').forEach(box=>{
  const b=$('button',box);if(!b)return;
  b.addEventListener('click',()=>{
    const f=document.createElement('iframe');
    f.src=box.dataset.src;f.title='Map: Sri Karpaga Vinayagar Labels, Madurai';f.loading='lazy';f.referrerPolicy='no-referrer-when-downgrade';f.allowFullscreen=true;
    box.textContent='';box.appendChild(f);box.classList.add('on');
  });
});

/* finish swatches: light follows the pointer; tap toggles on touch */
$$('.sw').forEach(s=>{
  s.addEventListener('pointermove',e=>{const r=s.getBoundingClientRect();s.style.setProperty('--mx',((e.clientX-r.left)/r.width).toFixed(3));s.style.setProperty('--my',((e.clientY-r.top)/r.height).toFixed(3))});
  s.addEventListener('click',()=>{$$('.sw.on').forEach(o=>{if(o!==s)o.classList.remove('on')});s.classList.toggle('on')});
  s.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();s.click()}});
});

/* lightbox */
const lb=$('dialog.lb');
if(lb){
  const img=$('img',lb),cap=$('p',lb);
  $$('[data-full]').forEach(b=>b.addEventListener('click',()=>{img.src=b.dataset.full;img.alt=b.dataset.cap||'';cap.textContent=b.dataset.cap||'';lb.showModal()}));
  $('.x',lb).addEventListener('click',()=>lb.close());
  lb.addEventListener('click',e=>{if(e.target===lb)lb.close()});
}

/* quote links pre-fill the form's label range */
$$('[data-product]').forEach(a=>a.addEventListener('click',()=>{try{sessionStorage.setItem('skvl-product',a.dataset.product)}catch(e){}}));
$$('form.form').forEach(form=>{
  const pick=v=>{const s=$('select[name="product"]',form);if(v&&s&&[...s.options].some(o=>o.value===v))s.value=v};
  try{pick(sessionStorage.getItem('skvl-product'))}catch(e){}
  pick(new URLSearchParams(location.search).get('product'));
  const msg=()=>{
    const d=new FormData(form),L=[];
    const need=$('input[name="need"]:checked',form);
    L.push('Hello, I am writing from your website.');
    if(need)L.push('Request: '+need.closest('label').textContent.trim());
    const sel=$('select[name="product"]',form);
    [['name','Name'],['company','Company'],['phone','Phone'],['email','Email'],['product','Label range'],['size','Label size'],['qty','Quantity'],['message','Details']].forEach(([k,l])=>{
      let v=(d.get(k)||'').toString().trim();
      if(k==='product'&&v&&sel)v=sel.options[sel.selectedIndex].text;
      if(v)L.push(l+': '+v);
    });
    return L.join('\n');
  };
  const ok=()=>{const e=$('.err',form);const n=form.elements.name.value.trim(),p=form.elements.phone.value.trim();if(!n||!p){e.textContent='Add your name and phone number so we can reply.';(n?form.elements.phone:form.elements.name).focus();return false}e.textContent='';return true};
  form.addEventListener('submit',e=>{e.preventDefault();if(!ok())return;window.open('https://wa.me/'+WA+'?text='+encodeURIComponent(msg()),'_blank','noopener')});
  const em=$('[data-email]',form);
  if(em)em.addEventListener('click',()=>{if(!ok())return;location.href='mailto:'+MAIL+'?subject='+encodeURIComponent('Label enquiry from '+form.elements.name.value.trim())+'&body='+encodeURIComponent(msg())});
});

$$('.yr-now').forEach(e=>e.textContent=new Date().getFullYear());
})();

/* ===================== v8: pointer, scroll and stock ===================== */
(function(){
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const FINE=matchMedia('(hover:hover) and (pointer:fine)').matches;
const root=document.documentElement;
root.classList.add('fx');
const lerp=(a,b,t)=>a+(b-a)*t,clamp=(v,a,b)=>Math.min(b,Math.max(a,v));

/* one animation loop; each task returns true while it still has work to do */
const tasks=new Set();let raf=0;
const loop=()=>{raf=0;let busy=false;tasks.forEach(f=>{if(f())busy=true});if(busy)raf=requestAnimationFrame(loop)};
const kick=()=>{if(!raf)raf=requestAnimationFrame(loop)};
addEventListener('scroll',kick,{passive:true});
addEventListener('resize',kick,{passive:true});

/* scroll progress under the header */
const prog=$('.prog');
if(prog)tasks.add(()=>{const h=root.scrollHeight-innerHeight;prog.style.setProperty('--p',h>0?(scrollY/h).toFixed(4):0);return false});

/* ---------- cursor ---------- */
let px=-100,py=-100;
if(FINE&&!RM){
  const c=document.createElement('div');c.className='kcur';c.setAttribute('aria-hidden','true');c.appendChild(document.createElement('span'));document.body.appendChild(c);
  const lab=c.firstChild;let cx=px,cy=py,shown=false;
  addEventListener('pointermove',e=>{if(e.pointerType!=='mouse')return;px=e.clientX;py=e.clientY;if(!shown){shown=true;cx=px;cy=py;c.classList.add('on')}kick()},{passive:true});
  document.addEventListener('mouseleave',()=>{shown=false;c.classList.remove('on')});
  document.addEventListener('pointerover',e=>{
    const t=e.target.closest('[data-cursor]'),a=e.target.closest('a,button,summary,label,select,[role="tab"],.sw');
    const tx=e.target.closest('input,textarea,select,iframe');
    c.classList.toggle('big',!!t&&!tx);c.classList.toggle('link',!t&&!!a);c.classList.toggle('txt',!!tx);
    lab.textContent=t?t.dataset.cursor:'';
  });
  addEventListener('pointerdown',()=>c.classList.add('down'));addEventListener('pointerup',()=>c.classList.remove('down'));
  tasks.add(()=>{cx=lerp(cx,px,.24);cy=lerp(cy,py,.24);c.style.transform=`translate3d(${cx.toFixed(1)}px,${cy.toFixed(1)}px,0)`;return Math.abs(cx-px)+Math.abs(cy-py)>.4});
}

/* ---------- hero stage: tilt, sheen, glow ---------- */
$$('[data-tilt]').forEach(st=>{
  const area=st.closest('.hero,.phero')||st,board=$('.board',st),max=+st.dataset.tilt||6;
  if(!FINE||RM||!board)return;
  let tx=0,ty=0,rx=0,ry=0;
  area.addEventListener('pointermove',e=>{
    const r=board.getBoundingClientRect(),x=(e.clientX-r.left)/r.width,y=(e.clientY-r.top)/r.height;
    tx=clamp(x-.5,-.8,.8);ty=clamp(y-.5,-.8,.8);
    board.style.setProperty('--gx',(x*100).toFixed(1)+'%');board.style.setProperty('--gy',(y*100).toFixed(1)+'%');
    const a=area.getBoundingClientRect();
    area.style.setProperty('--hx',(e.clientX-a.left).toFixed(0)+'px');area.style.setProperty('--hy',(e.clientY-a.top).toFixed(0)+'px');
    area.style.setProperty('--hpx',((e.clientX-a.left)/a.width-.5).toFixed(3));area.style.setProperty('--hpy',((e.clientY-a.top)/a.height-.5).toFixed(3));
    kick();
  });
  area.addEventListener('pointerleave',()=>{tx=0;ty=0;kick()});
  tasks.add(()=>{rx=lerp(rx,ty,.07);ry=lerp(ry,tx,.07);board.style.setProperty('--rx',(-rx*max).toFixed(2)+'deg');board.style.setProperty('--ry',(ry*max*1.3).toFixed(2)+'deg');return Math.abs(rx-ty)+Math.abs(ry-tx)>.002});
});

/* hero words and labels light each other up; on touch they take turns */
const hero=$('.hero');
if(hero){
  const us=$$('h1 u[data-k]',hero),labs=$$('.lab[data-k]',hero),stage=$('.stage',hero);
  const set=k=>{labs.forEach(l=>l.classList.toggle('hot',l.dataset.k===k));us.forEach(u=>u.classList.toggle('hot',u.dataset.k===k));if(stage)stage.classList.toggle('focus',k!=null)};
  let touched=false;
  const on=k=>()=>{touched=true;set(k)},off=()=>set(null);
  us.forEach(u=>{u.addEventListener('pointerenter',on(u.dataset.k));u.addEventListener('pointerleave',off)});
  labs.forEach(l=>{l.addEventListener('pointerenter',on(l.dataset.k));l.addEventListener('pointerleave',off);l.addEventListener('focus',on(l.dataset.k));l.addEventListener('blur',off)});
  if(!RM&&!FINE&&'IntersectionObserver' in window){
    let i=0,timer=0;
    const step=()=>{if(touched)return;set(String(i%labs.length));i++};
    new IntersectionObserver(es=>{es.forEach(e=>{clearInterval(timer);if(e.isIntersecting&&!touched){timer=setInterval(step,2600)}else if(!touched)set(null)})},{threshold:.4}).observe(stage||hero);
    hero.addEventListener('touchstart',()=>{touched=true;clearInterval(timer);set(null)},{passive:true});
  }
}

/* ---------- cards: tilt and spotlight ---------- */
if(FINE&&!RM){
  $$('.bento .ind,.fcard,.mv>div,.fcta-card,.askbox').forEach(el=>{
    const amt=el.matches('.fcta-card')?2.5:5;
    el.addEventListener('pointermove',e=>{const r=el.getBoundingClientRect(),x=(e.clientX-r.left)/r.width,y=(e.clientY-r.top)/r.height;
      el.style.setProperty('--mx',(x*100).toFixed(1)+'%');el.style.setProperty('--my',(y*100).toFixed(1)+'%');
      el.style.setProperty('--ty',((x-.5)*amt).toFixed(2)+'deg');el.style.setProperty('--tx',(-(y-.5)*amt).toFixed(2)+'deg')});
    el.addEventListener('pointerleave',()=>{el.style.setProperty('--tx','0deg');el.style.setProperty('--ty','0deg')});
  });
  $$('.kinds li,.ccards a,.why>div,.guide li,.lcard').forEach(el=>el.addEventListener('pointermove',e=>{const r=el.getBoundingClientRect();el.style.setProperty('--mx',(e.clientX-r.left).toFixed(0)+'px');el.style.setProperty('--my',(e.clientY-r.top).toFixed(0)+'px')}));
  /* magnetic buttons */
  $$('.btn.p,.btn.g,.npill,.fab,.wacard').forEach(el=>{
    el.addEventListener('pointermove',e=>{const r=el.getBoundingClientRect(),dx=e.clientX-(r.left+r.width/2),dy=e.clientY-(r.top+r.height/2);
      el.style.setProperty('--bx',clamp(dx*.18,-7,7).toFixed(1)+'px');el.style.setProperty('--by',clamp(dy*.3,-6,6).toFixed(1)+'px')});
    el.addEventListener('pointerleave',()=>{el.style.removeProperty('--bx');el.style.removeProperty('--by')});
  });
}

/* ---------- range rows: picture follows the pointer ---------- */
if(FINE&&!RM)$$('.rows').forEach(list=>{
  const pv=document.createElement('div');pv.className='rprev';pv.setAttribute('aria-hidden','true');const im=document.createElement('img');im.alt='';pv.appendChild(im);document.body.appendChild(pv);
  let x=0,y=0,tx=0,ty=0,rot=0,on=false;
  $$('a',list).forEach(a=>{const t=$('.th img',a);if(!t)return;
    const ss=(t.getAttribute('srcset')||'').split(',')[0].trim().split(' ')[0]||t.getAttribute('src');
    a.addEventListener('pointerenter',e=>{if(im.getAttribute('src')!==ss)im.src=ss;if(!on){x=tx=e.clientX;y=ty=e.clientY}on=true;pv.classList.add('on');kick()});
  });
  list.addEventListener('pointerleave',()=>{on=false;pv.classList.remove('on')});
  list.addEventListener('pointermove',e=>{tx=e.clientX;ty=e.clientY;kick()});
  addEventListener('scroll',()=>{if(on){on=false;pv.classList.remove('on')}},{passive:true});
  tasks.add(()=>{const dx=tx-x;x=lerp(x,tx,.17);y=lerp(y,ty,.17);rot=lerp(rot,clamp(dx*.08,-9,9),.12);pv.style.transform=`translate3d(${x.toFixed(1)}px,${y.toFixed(1)}px,0) rotate(${rot.toFixed(2)}deg)`;return Math.abs(dx)+Math.abs(ty-y)>.4||Math.abs(rot)>.05});
});

/* ---------- parallax ---------- */
const par=$$('[data-speed]');
if(par.length&&!RM)tasks.add(()=>{const H=innerHeight;par.forEach(el=>{const host=el.parentElement,r=host.getBoundingClientRect();if(r.bottom<-200||r.top>H+200)return;
  if(getComputedStyle(host).display==='none')return;const c=(r.top+r.height/2-H/2)/H;el.style.setProperty('--py',(c*-(+el.dataset.speed)*H*.6).toFixed(1)+'px')});return false});

/* ---------- label web speeds up with the scroll ---------- */
const track=$('.web .track');
if(track&&!RM&&track.getAnimations){
  let last=scrollY,boost=0;
  addEventListener('scroll',()=>{boost=Math.min(boost+Math.abs(scrollY-last)/40,6);last=scrollY;kick()},{passive:true});
  tasks.add(()=>{const a=track.getAnimations()[0];if(!a)return false;boost*=.93;a.playbackRate=1+boost;return boost>.02});
}

/* ---------- reveals: below the fold only, so nothing visible ever blinks ---------- */
if(!RM&&'IntersectionObserver' in window){
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;const el=e.target;el.classList.add('in');io.unobserve(el);
    if(el.classList.contains('rv'))setTimeout(()=>el.classList.remove('rv','rv-up','rv-img','rv-stick','in'),1400+(parseInt(el.style.getPropertyValue('--d'))||0))}),{rootMargin:'0px 0px -6% 0px',threshold:.06});
  const H=innerHeight*.95;
  const below=el=>el.getBoundingClientRect().top>H;
  const groups=[
    ['.shead>div,.split .copy,.press>div:last-child,.pband .b,.faq-grid .side,.fcta-card,.biz,.qcard,.lcard,.sbar,.sctl,.gchips,.fcta,.then-now>div,.mv>div,.two-col>div,.after,.chips,.rlinks,.snote,.sstrip','up'],
    ['.bento .ind,.collage figure,.photo,.tscroll,.rows li,.faq details,.kinds li,.why>div,.steps li,.shelf li,.ccards a,.values>div,.guide li,.unwind figure,.sw,.fails .fcard,.ftr .cols>div','up'],
    ['.works .wcard','stick'],
  ];
  groups.forEach(([sel,kind])=>$$(sel).forEach(el=>{
    if(!below(el))return;
    const sib=[...el.parentElement.children];const k=Math.max(0,sib.indexOf(el));
    el.style.setProperty('--d',Math.min(k,7)*70+'ms');el.classList.add('rv','rv-'+kind);io.observe(el);
  }));
  /* headings rise word by word */
  $$('.shead h2,.press h2,.pband h2,.split h2,.faq-grid h2,.fcta-card h2,.sgroup h3').forEach(h=>{
    if(!below(h)||h.children.length)return;
    const words=h.textContent.trim().split(/\s+/);h.textContent='';
    words.forEach((w,i)=>{const s=document.createElement('span');s.className='w';s.style.setProperty('--i',i);s.textContent=w;h.appendChild(s);if(i<words.length-1)h.appendChild(document.createTextNode(' '))});
    h.classList.add('ws');io.observe(h);
  });
}

/* ---------- FAQ opens and closes smoothly ---------- */
if(!RM)$$('.faq details').forEach(d=>{
  const s=$('summary',d),p=$('p',d);if(!s||!p)return;let busy=false;
  s.addEventListener('click',e=>{e.preventDefault();if(busy)return;busy=true;
    if(d.open){const h=p.offsetHeight;const a=p.animate([{height:h+'px',opacity:1},{height:'0px',opacity:0}],{duration:300,easing:'cubic-bezier(.16,1,.3,1)'});a.onfinish=()=>{d.open=false;busy=false}}
    else{d.open=true;const h=p.offsetHeight;const a=p.animate([{height:'0px',opacity:0},{height:h+'px',opacity:1}],{duration:420,easing:'cubic-bezier(.16,1,.3,1)'});a.onfinish=()=>{busy=false}}
  });
});

kick();

/* ===================== ready stock ===================== */
const grid=$('#sgrid');
if(grid){
  const WA='919443326264';
  const live=$('.live'),liveTx=$('.live span'),count=$('.scount'),q=$('#sq'),only=$('#sin'),empty=$('.sempty');
  const chips=$$('.gchip');let group='',items=[];
  const ORDER=['Paper labels','Thermal labels','Colour stickers','Polyester labels','Jewellery tags','Tags','Ribbons and rolls'];
  const norm=s=>s.toLowerCase().replace(/\s*(x|\*|×|by)\s*/g,'x').replace(/mm|cm/g,'').replace(/\s+/g,' ').trim();
  const st=v=>{v=(v||'').toLowerCase();return v.includes('out')?'out':v.includes('low')?'low':v.includes('in')?'in':'ask'};
  const ST={in:'In stock',low:'Low stock',out:'Out of stock',ask:'Call to check'};
  const dims=s=>{const m=s.match(/(\d+(?:\.\d+)?)\s*(?:mm|in|m)?\s*×\s*(\d+(?:\.\d+)?)/);return m?[+m[1],+m[2]]:[0,0]};
  const csv=t=>{const rows=[];let row=[],f='',qd=false;for(let i=0;i<t.length;i++){const c=t[i];
    if(qd){if(c==='"'){if(t[i+1]==='"'){f+='"';i++}else qd=false}else f+=c}
    else if(c==='"')qd=true;else if(c===','){row.push(f);f=''}else if(c==='\n'||c==='\r'){if(c==='\r'&&t[i+1]==='\n')i++;row.push(f);rows.push(row);row=[];f=''}else f+=c}
    if(f!==''||row.length){row.push(f);rows.push(row)}return rows};
  const fromCsv=t=>{const r=csv(t);if(r.length<2)throw new Error('empty');const h=r[0].map(x=>x.trim().toLowerCase());
    const ix=(name,fb)=>{const k=h.indexOf(name);return k<0?fb:k};
    const iS=ix('size',1),iT=ix('shown on website as',2),iG=ix('group',3),iK=ix('stock',4),iW=ix('show on website',5);
    return r.slice(1).filter(x=>(x[iS]||'').trim()&&(x[iW]||'').trim().toLowerCase()!=='false')
      .map(x=>({size:x[iS].trim(),type:(x[iT]||'').trim(),group:(x[iG]||'').trim()||'Other',s:st(x[iK])}))};
  const card=(it,i)=>{const [w,h]=dims(it.size),roll=it.group==='Ribbons and rolls';
    const sc=Math.min(46/Math.max(w,h,1),2.2),bw=Math.max(8,Math.round(w*sc)),bh=Math.max(6,Math.round(h*sc));
    const msg=`Hello, is ${it.size} ${it.type.toLowerCase()} in stock? I need: `;
    const a=document.createElement('article');a.className='sk';a.dataset.s=it.s;a.style.setProperty('--i',Math.min(i,30));
    a.innerHTML=`<span class="shape${roll?' roll':''}" aria-hidden="true"><i${roll?'':` style="width:${bw}px;height:${bh}px"`}></i></span><b class="sz"></b><span class="ty"></span><span class="st"></span><a class="ask" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2z"/></svg>Ask on WhatsApp</a>`;
    $('.sz',a).textContent=it.size;$('.ty',a).textContent=it.type;$('.st',a).textContent=ST[it.s];
    const ask=$('.ask',a);ask.href='https://wa.me/'+WA+'?text='+encodeURIComponent(msg);ask.setAttribute('aria-label',`Ask on WhatsApp about ${it.size} ${it.type}`);
    return a};
  const render=()=>{
    const v=norm(q.value||''),hide=only.checked;
    const list=items.filter(it=>(!group||it.group===group)&&(!hide||it.s!=='out')&&(!v||norm(it.size+' '+it.type+' '+it.group).includes(v)||norm(it.size).replace(/ /g,'').includes(v.replace(/ /g,''))));
    grid.textContent='';
    const groups=[...new Set(items.map(i=>i.group))].sort((a,b)=>(ORDER.indexOf(a)+99)%99-(ORDER.indexOf(b)+99)%99);
    let n=0;
    groups.forEach(g=>{const its=list.filter(i=>i.group===g);if(!its.length)return;
      const sec=document.createElement('section');sec.className='sgroup';sec.id=encodeURIComponent(g);
      const h=document.createElement('h3');h.textContent=g+' ';const sm=document.createElement('small');sm.textContent=its.length+(its.length>1?' sizes':' size');h.appendChild(sm);
      const c=document.createElement('div');c.className='cards';its.forEach(it=>c.appendChild(card(it,n++)));
      sec.append(h,c);grid.appendChild(sec)});
    empty.hidden=list.length>0;
    const ins=list.filter(i=>i.s==='in').length,low=list.filter(i=>i.s==='low').length,out=list.filter(i=>i.s==='out').length;
    count.textContent=!list.length?'No sizes match':(ins||low||out)?`${list.length} sizes shown: ${ins} in stock${low?`, ${low} low`:''}${out?`, ${out} out of stock`:''}`:`${list.length} sizes on our list`;
    chips.forEach(c=>{const g=c.dataset.g,k=items.filter(i=>!g||i.group===g).length;let b=$('b',c);if(!b){b=document.createElement('b');c.appendChild(b)}b.textContent=k;c.hidden=!!g&&!k});
  };
  const start=(data,state)=>{
    items=data.map(it=>({...it,_w:dims(it.size)})).sort((a,b)=>ORDER.indexOf(a.group)-ORDER.indexOf(b.group)||a._w[0]-b._w[0]||a._w[1]-b._w[1]);
    live.dataset.state=state;
    const t=new Date().toLocaleTimeString([], {hour:'numeric',minute:'2-digit'});
    liveTx.textContent=state==='live'?`Live from our stock sheet, checked at ${t}`:'Showing our saved list. Please call to confirm today\'s stock';
    const h=decodeURIComponent(location.hash.slice(1));if(h&&ORDER.includes(h)){group=h;chips.forEach(c=>c.setAttribute('aria-pressed',c.dataset.g===h))}
    render();
  };
  chips.forEach(c=>c.addEventListener('click',()=>{group=c.dataset.g;chips.forEach(x=>x.setAttribute('aria-pressed',x===c));history.replaceState(null,'',group?'#'+encodeURIComponent(group):location.pathname);render()}));
  let tm;q.addEventListener('input',()=>{clearTimeout(tm);tm=setTimeout(render,120)});
  only.addEventListener('change',render);
  const snap=()=>{try{return JSON.parse($('#stock-snap').textContent).map(x=>({size:x.size,type:x.type,group:x.group,s:'ask'}))}catch(e){return[]}};
  const ctl=window.AbortController?new AbortController():null;const to=setTimeout(()=>ctl&&ctl.abort(),9000);
  fetch(grid.dataset.src+'&t='+Date.now(),{signal:ctl?ctl.signal:undefined,cache:'no-store'})
    .then(r=>{if(!r.ok)throw new Error(r.status);return r.text()})
    .then(t=>{clearTimeout(to);const d=fromCsv(t);if(!d.length)throw new Error('no rows');start(d,'live')})
    .catch(()=>{clearTimeout(to);start(snap(),'saved')});
}
})();
