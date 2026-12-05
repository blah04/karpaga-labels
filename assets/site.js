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
$$('[role="tablist"]:not([data-own])').forEach(list=>{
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

let px=-100,py=-100;
/* ---------- parallax ---------- */
const par=$$('[data-speed]');
if(par.length&&!RM)tasks.add(()=>{const H=innerHeight;par.forEach(el=>{const host=el.parentElement,r=host.getBoundingClientRect();if(r.bottom<-200||r.top>H+200)return;
  if(getComputedStyle(host).display==='none')return;const c=(r.top+r.height/2-H/2)/H;el.style.setProperty('--py',(c*-(+el.dataset.speed)*H*.6).toFixed(1)+'px')});return false});

/* ---------- reveals: below the fold only, so nothing visible ever blinks ---------- */
if(!RM&&'IntersectionObserver' in window){
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;const el=e.target;el.classList.add('in');io.unobserve(el);
    if(el.classList.contains('rv'))setTimeout(()=>el.classList.remove('rv','rv-up','rv-img','rv-stick','in'),1400+(parseInt(el.style.getPropertyValue('--d'))||0))}),{rootMargin:'0px 0px -6% 0px',threshold:.06});
  const H=innerHeight*.95;
  const below=el=>el.getBoundingClientRect().top>H;
  const groups=[
    ['.shead>div,.split .copy,.press>div:last-child,.pband .b,.faq-grid .side,.fcta-card,.biz,.qcard,.lcard,.sbar,.sctl,.gchips,.fcta,.then-now>div,.mv>div,.two-col>div,.after,.chips,.rlinks,.snote,.sstrip','up'],
    ['.bento .ind,.collage figure,.photo,.tscroll,.rows li,.faq details,.kinds li,.why>div,.steps li,.shelf li,.ccards a,.values>div,.guide li,.unwind figure,.sw,.fails .fcard,.ftr .cols>div','up'],
    ['.works .wcard,.rx-list li,.fails2 .fx2,.pgrid figure,.facts>div','up'],
  ];
  groups.forEach(([sel,kind])=>$$(sel).forEach(el=>{
    if(!below(el))return;
    const sib=[...el.parentElement.children];const k=Math.max(0,sib.indexOf(el));
    el.style.setProperty('--d',Math.min(k,7)*70+'ms');el.classList.add('rv','rv-'+kind);io.observe(el);
  }));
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

/* ===================== v9: spec selector, range explorer, quiet depth ===================== */
(function(){
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const FINE=matchMedia('(hover:hover) and (pointer:fine)').matches;

/* ---------- hero: what will the label go through? ---------- */
const spec=$('[data-spec]');
if(spec){
  const tabs=$$('[role="tab"]',spec),panels=tabs.map(t=>document.getElementById(t.getAttribute('aria-controls')));
  const DWELL=6500;let cur=0,timer=0,auto=!RM,inView=false,held=false;
  const sel=(i,focus)=>{cur=(i+tabs.length)%tabs.length;
    tabs.forEach((t,k)=>{const on=k===cur;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;panels[k].hidden=!on;
      const bar=$('i',t);if(bar){bar.style.animation='none';void bar.offsetWidth;bar.style.animation=''}});
    if(focus)tabs[cur].focus();arm()};
  const arm=()=>{clearTimeout(timer);spec.classList.toggle('play',auto&&inView&&!held);if(auto&&inView&&!held)timer=setTimeout(()=>sel(cur+1),DWELL)};
  const stop=()=>{auto=false;arm()};
  tabs.forEach((t,k)=>{
    t.addEventListener('click',()=>{stop();sel(k)});
    t.addEventListener('keydown',e=>{let n=null;if(e.key==='ArrowRight'||e.key==='ArrowDown')n=k+1;if(e.key==='ArrowLeft'||e.key==='ArrowUp')n=k-1;if(e.key==='Home')n=0;if(e.key==='End')n=tabs.length-1;if(n!==null){e.preventDefault();stop();sel(n,true)}});
  });
  spec.addEventListener('pointerenter',()=>{held=true;arm()});spec.addEventListener('pointerleave',()=>{held=false;arm()});
  spec.addEventListener('focusin',()=>{held=true;arm()});spec.addEventListener('focusout',()=>{held=false;arm()});
  if('IntersectionObserver' in window)new IntersectionObserver(es=>es.forEach(e=>{inView=e.isIntersecting;arm()}),{threshold:.35}).observe(spec);
  /* a little depth: the picture leans toward the pointer */
  const media=$('.spanels',spec);
  if(FINE&&!RM&&media){
    let tx=0,ty=0,rx=0,ry=0,raf=0;
    const step=()=>{rx+=(ty-rx)*.08;ry+=(tx-ry)*.08;media.style.setProperty('--rx',(-rx*1.2).toFixed(2)+'deg');media.style.setProperty('--ry',(ry*1.8).toFixed(2)+'deg');
      raf=Math.abs(rx-ty)+Math.abs(ry-tx)>.002?requestAnimationFrame(step):0};
    const hero=spec;
    hero.addEventListener('pointermove',e=>{const r=media.getBoundingClientRect();tx=Math.max(-1,Math.min(1,(e.clientX-r.left)/r.width-.5));ty=Math.max(-1,Math.min(1,(e.clientY-r.top)/r.height-.5));if(!raf)raf=requestAnimationFrame(step)});
    hero.addEventListener('pointerleave',()=>{tx=0;ty=0;if(!raf)raf=requestAnimationFrame(step)});
  }
}

/* ---------- range explorer: the list drives the large picture ---------- */
$$('.rx').forEach(rx=>{
  const links=$$('.rx-list a',rx),figs=$$('.rx-p',rx);
  const set=i=>{links.forEach(a=>a.classList.toggle('on',a.dataset.i===i));figs.forEach(f=>f.classList.toggle('on',f.dataset.i===i))};
  links.forEach(a=>{a.addEventListener('pointerenter',()=>set(a.dataset.i));a.addEventListener('focus',()=>set(a.dataset.i))});
});
/* ---------- hero video: plays only when wanted, in view and with motion allowed ---------- */
const hv=$('.hvid'),vb=$('.vctl');
if(hv&&vb){
  const sd=navigator.connection&&navigator.connection.saveData;
  let want=!RM&&!sd,seen=true;
  const label=()=>{vb.classList.toggle('paused',!want);vb.setAttribute('aria-label',want?'Pause the background video':'Play the background video')};
  const sync=()=>{if(want&&seen){if(!hv.getAttribute('src')){hv.src=hv.dataset.src}const pr=hv.play();if(pr&&pr.catch)pr.catch(()=>{want=false;label()})}else if(!hv.paused)hv.pause()};
  vb.hidden=false;label();
  vb.addEventListener('click',()=>{want=!want;label();sync()});
  if('IntersectionObserver' in window)new IntersectionObserver(es=>es.forEach(e=>{seen=e.isIntersecting;sync()}),{threshold:.05}).observe(hv);
  document.addEventListener('visibilitychange',()=>{seen=!document.hidden;sync()});
  sync();
}

/* ---------- press line: runs while in view; a caption lights its station ---------- */
$$('figure.pl').forEach(pl=>{
  if(!RM&&'IntersectionObserver' in window)new IntersectionObserver(es=>es.forEach(e=>pl.classList.toggle('run',e.isIntersecting)),{threshold:.15}).observe(pl);
  $$('.plcap li',pl).forEach(li=>{
    li.addEventListener('pointerenter',()=>{pl.dataset.hl=li.dataset.s});
    li.addEventListener('pointerleave',()=>{delete pl.dataset.hl});
  });
});
})();

/* ===================== v10: label drawings, where-used bench, options, stock list ===================== */
(function(){
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const WA='919443326264';
let uid=0;
const INK='#16181d',OR='#ff6600';
const PAL={
  gold:['#9b6e1f','#e6c46a','#fff0bd','#cfa246','#8f651c'],
  silver:['#9ba2aa','#e6eaee','#ffffff','#c2c8ce','#8f969e'],
  holo:['#ffc4e6','#c4e9ff','#fff4ad','#d4c4ff','#b9f2d8','#ffcfb3']
};
const grad=(id,c,x2=1,y2=.7)=>`<linearGradient id="${id}" x1="0" y1="0" x2="${x2}" y2="${y2}">${c.map((s,i)=>`<stop offset="${(i/(c.length-1)).toFixed(2)}" stop-color="${s}"/>`).join('')}</linearGradient>`;
const rr=(x,y,w,h,f,o='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${f}" ${o}/>`;
const BARS=[2,1,3,1,1,2,1,3,2,1,1,2,3,1,2,1,1,3,1,2,2,1,3,1];
const bars=(x,y,w,h,col=INK)=>{let s='',cx=x;const unit=w/BARS.reduce((a,b)=>a+b+1,0);BARS.forEach((b,i)=>{if(i%2===0)s+=rr(cx.toFixed(2),y,(b*unit).toFixed(2),h,col);cx+=(b+1)*unit});return s};
const dots=(x0,y0,w,h,nx,ny,r,col)=>{let s='';for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const x=x0+(i+.5+(j%2?.5:0))*w/nx,y=y0+(j+.5)*h/ny;if(x<x0+w)s+=`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r}" fill="${col}"/>`}return s};

/* ---------- isometric layer for the build stack ---------- */
const M='matrix(.736 .425 -.736 .425 80 34)';
function layer(role,k){
  const id='ly'+(++uid);let defs='',fill='#fff',side='#d8d3c9',stroke='rgba(22,24,29,.2)',dash='',deco='',t=4,sheen=false;
  const g=(name)=>{defs+=grad(id+'g',PAL[name]);return `url(#${id}g)`};
  const print=(c=INK)=>rr(-50,-30,15,60,OR,'opacity=".92"')+rr(-26,-15,52,5,c,'opacity=".78"')+rr(-26,-5,40,4,c,'opacity=".42"')+rr(-26,4,46,4,c,'opacity=".42"')+rr(-26,13,28,4,c,'opacity=".3"');
  if(role==='finish'){
    if(k==='none'){fill='none';side='none';stroke='#b3ada2';dash='stroke-dasharray="4 4"';t=0}
    else if(k==='varnish'||k==='lam'){fill='rgba(205,228,243,.58)';side='rgba(140,172,194,.55)';stroke='rgba(80,118,145,.55)';sheen=true;t=k==='lam'?6:3}
    else if(k==='matte'){fill='rgba(226,230,234,.8)';side='rgba(160,168,176,.6)';stroke='rgba(100,110,120,.5)';deco=dots(-50,-30,100,60,14,8,.6,'rgba(22,24,29,.12)');t=4}
    else if(k==='foil'){fill=g('gold');side='#8a611a';stroke='rgba(110,78,20,.6)';sheen=true;t=3}
    else if(k==='holo'){fill=g('holo');side='#b7a8d8';stroke='rgba(120,100,160,.45)';sheen=true;t=3}
    else if(k==='emboss'){fill=g('gold');side='#8a611a';stroke='rgba(110,78,20,.6)';t=3;deco=`<circle cx="2" cy="3" r="15" fill="rgba(90,60,10,.35)"/><circle cx="0" cy="0" r="15" fill="url(#${id}g)" stroke="rgba(255,255,255,.85)" stroke-width="1.6"/><circle cx="0" cy="0" r="8" fill="none" stroke="rgba(110,78,20,.55)" stroke-width="1.4"/>`}
  }else if(role==='face'){
    if(k==='dt'){deco=bars(-28,-17,56,26)+rr(-28,13,56,4,INK,'opacity=".5"')}
    else if(k==='chromo'||k==='maplitho'){deco=print()}
    else if(k==='pp'||k==='petw'){deco=print();sheen=true}
    else if(k==='clear'){fill='rgba(222,236,244,.45)';side='rgba(150,178,196,.5)';stroke='rgba(80,118,145,.5)';deco=print();t=2}
    else if(k==='silver'||k==='pets'){fill=g('silver');side='#8f969e';deco=print()}
    else if(k==='gold'){fill=g('gold');side='#8a611a';deco=print()}
    else if(k==='holo'){fill=g('holo');side='#b7a8d8';deco=print();sheen=true}
    else if(k==='synthetic'){deco=rr(-50,-30,100,9,'#f29bc0')+bars(-22,-14,44,18)+rr(-22,9,44,4,INK,'opacity=".45"')}
    else if(k==='void'){fill=g('silver');side='#8f969e';let v='';for(let j=0;j<5;j++)for(let i=0;i<6;i++)v+=rr(-46+i*16+(j%2?8:0),-26+j*12,10,4,INK,'opacity=".22"');deco=v}
    else if(k==='colour'){fill='#ffa566';side='#d27a3a';deco=rr(-26,-5,40,4,INK,'opacity=".35"')}
    else if(k==='textured'){fill='#efe6d6';side='#cbbfa9';let v='';for(let j=0;j<12;j++)v+=rr(-50,-29+j*5,100,.7,'#b8a98e','opacity=".45"');deco=v+print()}
  }else if(role==='glue'){
    if(k==='strong'){fill='#ead594';side='#c2a85c';deco=dots(-50,-30,100,60,13,8,1.5,'#b7953f')}
    else if(k==='remov'){fill='#f6eed5';side='#d6c9a3';deco=dots(-50,-30,100,60,7,4,1.3,'#cdb97f')}
    else{fill='#f1e4bd';side='#cdb578';deco=dots(-50,-30,100,60,10,6,1.4,'#c6a85a')}
  }else if(role==='supply'){
    if(k==='roll'){fill='#ebdcb6';side='#c7b285';let v='';for(let i=0;i<3;i++)v+=`<rect x="${-44+i*31}" y="-22" width="26" height="44" rx="4" fill="#fff" stroke="rgba(22,24,29,.18)"/>`;deco=v}
    else{fill='#fff';side='#d3cec4';const nx=k==='a4'?4:3,ny=k==='a4'?3:2;let v='';for(let j=0;j<ny;j++)for(let i=0;i<nx;i++)v+=`<rect x="${-44+i*(88/nx)}" y="${-24+j*(48/ny)}" width="${88/nx-5}" height="${48/ny-5}" rx="3" fill="none" stroke="rgba(22,24,29,.25)"/>`;deco=v}
  }
  const sh=sheen?`<path d="M-34 -30 L-16 -30 L16 30 L-2 30 Z" fill="#fff" opacity=".45"/>`:'';
  return `<svg viewBox="0 0 160 80" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false"><defs>${defs}<clipPath id="${id}c"><rect x="-50" y="-30" width="100" height="60" rx="7"/></clipPath></defs>`
    +(t&&side!=='none'?`<g transform="translate(0 ${t})"><g transform="${M}"><rect x="-50" y="-30" width="100" height="60" rx="7" fill="${side}"/></g></g>`:'')
    +`<g transform="${M}"><rect x="-50" y="-30" width="100" height="60" rx="7" fill="${fill}" stroke="${stroke}" stroke-width="1.3" vector-effect="non-scaling-stroke" ${dash}/><g clip-path="url(#${id}c)">${deco}${sh}</g></g></svg>`;
}

/* ---------- flat label for the options preview ---------- */
function shapeOf(s){
  switch(s){
    case 'rounded':return{d:'M95 74h170a20 20 0 0 1 20 20v52a20 20 0 0 1-20 20H95a20 20 0 0 1-20-20V94a20 20 0 0 1 20-20z',x:75,y:74,w:210,h:92};
    case 'oval':return{d:'M180 66a100 56 0 1 1 0 112a100 56 0 1 1 0-112z',x:80,y:66,w:200,h:112};
    case 'round':return{d:'M180 54a66 66 0 1 1 0 132a66 66 0 1 1 0-132z',x:114,y:54,w:132,h:132};
    case 'dumbbell':return{d:'M58 98h72a6 6 0 0 1 6 6v8h88v-8a6 6 0 0 1 6-6h72a6 6 0 0 1 6 6v36a6 6 0 0 1-6 6h-72a6 6 0 0 1-6-6v-8h-88v8a6 6 0 0 1-6 6H58a6 6 0 0 1-6-6v-36a6 6 0 0 1 6-6z',x:52,y:98,w:256,h:48,dumb:true};
    case 'strip':return{d:'M48 98h264a4 4 0 0 1 4 4v40a4 4 0 0 1-4 4H48a4 4 0 0 1-4-4v-40a4 4 0 0 1 4-4z',x:44,y:98,w:272,h:48};
    case 'custom':return{d:'M96 186V98q0-26 26-26h18q14-22 40-22t40 22h18q26 0 26 26v88q0 8-8 8H104q-8 0-8-8z',x:96,y:50,w:168,h:144};
    default:return{d:'M84 70h192a4 4 0 0 1 4 4v92a4 4 0 0 1-4 4H84a4 4 0 0 1-4-4V74a4 4 0 0 1 4-4z',x:80,y:70,w:200,h:100};
  }
}
function flat(o){
  const id='fl'+(++uid),S=shapeOf(o.shape);let defs='';
  const g=(n)=>{defs+=grad(id+n,PAL[n]);return `url(#${id}${n})`};
  let fill='#fff',stroke='rgba(22,24,29,.2)',op='';
  const st=o.stock;
  if(st==='silver'||st==='pets'||st==='void')fill=g('silver');
  else if(st==='gold')fill=g('gold');
  else if(st==='holo')fill=g('holo');
  else if(st==='clear'){fill='rgba(255,255,255,.28)';stroke='rgba(60,90,110,.45)'}
  else if(st==='colour')fill='#ffa566';
  else if(st==='textured')fill='#f0e8da';
  else if(st==='maplitho')fill='#fdfcf6';
  /* print */
  const {x,y,w,h}=S,cx=x+w/2,cy=y+h/2;
  const one=o.finish==='colour1',multi=o.finish==='multi';
  const ink=one?OR:INK;
  const foilLogo=o.finish==='foil'||o.finish==='emboss';
  const logoFill=foilLogo?g('gold'):'none',logoStroke=foilLogo?'rgba(110,78,20,.55)':(multi?OR:ink);
  let pr='';
  const barcode=(o.range==='barcode-labels'||o.range==='industrial-labels'||st==='dt'||st==='synthetic');
  if(S.dumb){
    pr+=rr(x+12,y+10,58,6,ink,'opacity=".75"')+rr(x+12,y+21,44,5,ink,'opacity=".45"')+rr(x+12,y+31,50,5,ink,'opacity=".45"');
    pr+=bars(x+w-70,y+10,58,22)+rr(x+w-70,y+35,58,4,INK,'opacity=".45"');
  }else if(o.shape==='round'){
    pr+=`<circle cx="${cx}" cy="${cy-14}" r="22" fill="${logoFill}" stroke="${logoStroke}" stroke-width="3"/>`+rr(cx-40,cy+20,80,7,ink,'opacity=".7"')+rr(cx-28,cy+33,56,5,ink,'opacity=".4"');
  }else if(o.shape==='strip'){
    pr+=`<circle cx="${x+26}" cy="${cy}" r="13" fill="${logoFill}" stroke="${logoStroke}" stroke-width="2.5"/>`+rr(x+48,cy-9,120,6,ink,'opacity=".72"')+rr(x+48,cy+3,90,5,ink,'opacity=".4"');
    if(barcode)pr+=bars(x+w-86,y+8,72,32);
  }else{
    const lx=x+w*.22,ly=cy-(barcode?14:0),lr=Math.min(h,w)*.17;
    if(multi)pr+=rr(x,y,w*.09,h,'#2f7de1','opacity=".9"');
    if(o.finish==='preprint')pr+=rr(x,y,w*.1,h,OR,'opacity=".92"');
    pr+=`<circle cx="${lx}" cy="${ly}" r="${lr}" fill="${logoFill}" stroke="${logoStroke}" stroke-width="3"/>`;
    const tx=x+w*.42,tw=w*.46;
    pr+=rr(tx,ly-lr+2,tw,7,ink,'opacity=".75"')+rr(tx,ly-lr+15,tw*.72,5,multi?OR:ink,'opacity=".5"')+rr(tx,ly-lr+26,tw*.86,5,ink,'opacity=".4"');
    if(barcode)pr+=bars(x+w*.14,y+h*.62,w*.72,h*.26);
  }
  if(o.finish==='serial')pr+=`<text x="${x+w-12}" y="${y+h-10}" text-anchor="end" font-family="ui-monospace,Menlo,monospace" font-size="13" fill="${INK}" opacity=".8">No. 004218</text>`;
  if(o.finish==='foil')pr+=`<path d="${S.d}" fill="none" stroke="${g('gold')}" stroke-width="10" opacity=".95"/>`;
  if(o.finish==='emboss')pr+=`<path d="${S.d}" fill="none" stroke="rgba(255,255,255,.7)" stroke-width="3" transform="translate(-1 -1)"/>`;
  if(o.finish==='holo'&&st!=='holo')pr+=`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${g('holo')}" opacity=".62"/>`;
  if(st==='void'){let v='';for(let j=0;j<6;j++)for(let i=0;i<9;i++)v+=rr(x+6+i*30+(j%2?15:0),y+8+j*22,18,5,INK,'opacity=".12"');pr=v+pr}
  let sheen='';
  if(o.finish==='varnish'||o.finish==='lam'||o.finish==='foil'||o.finish==='holo'||st==='pp'||st==='petw'||st==='holo'||st==='clear')
    sheen=`<path d="M${x+w*.18} ${y-4} L${x+w*.34} ${y-4} L${x+w*.12} ${y+h+4} L${x-w*.04} ${y+h+4} Z" fill="#fff" opacity="${o.finish==='lam'?.5:.34}"/>`;
  if(o.finish==='matte')op='opacity=".97"';
  /* liner or sheet behind */
  let bg='',fg='',dx=0;
  if(o.supply==='roll'){
    dx=44;const ly=y-16,lh=h+32,cy=ly+lh/2,R=Math.min(112,lh/2+30);
    bg=`<rect x="20" y="${ly}" width="360" height="${lh}" fill="#ebdcb6"/><rect x="20" y="${ly}" width="360" height="${lh}" fill="none" stroke="rgba(22,24,29,.08)"/>`+
       `<path d="${S.d}" transform="translate(${dx+w+24} 0)" fill="${fill}" stroke="${stroke}" opacity=".6"/>`;
    fg=`<defs><radialGradient id="${id}r" cx=".5" cy=".5" r=".5"><stop offset=".32" stop-color="#d4c7ae"/><stop offset=".36" stop-color="#fff"/><stop offset=".8" stop-color="#f4efe4"/><stop offset="1" stop-color="#ddd3bf"/></radialGradient></defs>`+
       `<circle cx="26" cy="${cy}" r="${R}" fill="url(#${id}r)" stroke="rgba(22,24,29,.16)"/>`+
       [.5,.62,.74,.86].map(f=>`<circle cx="26" cy="${cy}" r="${(R*f).toFixed(1)}" fill="none" stroke="rgba(22,24,29,.06)"/>`).join('')+
       `<circle cx="26" cy="${cy}" r="${(R*.3).toFixed(1)}" fill="#c9b994" stroke="rgba(22,24,29,.15)"/><circle cx="26" cy="${cy}" r="${(R*.22).toFixed(1)}" fill="#efe9dd"/>`;
  }else{
    const a4=o.supply==='a4';
    bg=`<rect x="22" y="${a4?6:14}" width="316" height="${a4?228:212}" rx="6" fill="#fff" stroke="rgba(22,24,29,.12)"/>`;
  }
  return `<svg viewBox="0 0 360 240" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false"><defs>${defs}<clipPath id="${id}c"><path d="${S.d}"/></clipPath><filter id="${id}s" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#16181d" flood-opacity=".18"/></filter></defs>`
    +bg+`<g transform="translate(${dx} 0)"><g filter="url(#${id}s)"><path d="${S.d}" fill="${fill}" stroke="${stroke}" stroke-width="1.2" ${op}/></g><g clip-path="url(#${id}c)">${pr}${sheen}</g></g>`+fg+`</svg>`;
}

/* ---------- small swatches for the option chips ---------- */
function swatch(f,k){
  const id='sw'+(++uid);
  if(f==='stock'){
    let fill='#fff',defs='',stroke='rgba(22,24,29,.25)';
    if(k==='silver'||k==='pets'||k==='void'){defs=grad(id,PAL.silver);fill=`url(#${id})`}
    else if(k==='gold'){defs=grad(id,PAL.gold);fill=`url(#${id})`}
    else if(k==='holo'){defs=grad(id,PAL.holo);fill=`url(#${id})`}
    else if(k==='clear'){fill='rgba(205,228,243,.45)';stroke='rgba(60,90,110,.5)'}
    else if(k==='colour')fill='#ffa566';else if(k==='textured')fill='#efe6d6';
    const extra=k==='dt'?bars(7,8,14,10):k==='synthetic'?rr(4,4,20,4,'#f29bc0'):k==='void'?rr(8,10,12,3,INK,'opacity=".3"'):'';
    return `<svg viewBox="0 0 28 22"><defs>${defs}</defs><rect x="2.5" y="2.5" width="23" height="17" rx="3" fill="${fill}" stroke="${stroke}"/>${extra}</svg>`;
  }
  if(f==='finish'){
    const b=`<rect x="2.5" y="2.5" width="23" height="17" rx="3" `;
    switch(k){
      case 'foil':case 'emboss':return `<svg viewBox="0 0 28 22"><defs>${grad(id,PAL.gold)}</defs>${b}fill="url(#${id})" stroke="rgba(110,78,20,.5)"/>${k==='emboss'?'<circle cx="14" cy="11" r="5" fill="none" stroke="#fff" stroke-width="1.4"/>':''}</svg>`;
      case 'holo':return `<svg viewBox="0 0 28 22"><defs>${grad(id,PAL.holo)}</defs>${b}fill="url(#${id})" stroke="rgba(120,100,160,.5)"/></svg>`;
      case 'varnish':case 'lam':return `<svg viewBox="0 0 28 22">${b}fill="#e8f2f9" stroke="rgba(60,90,110,.45)"/><path d="M9 3h5l-6 16H3z" fill="#fff"/></svg>`;
      case 'matte':return `<svg viewBox="0 0 28 22">${b}fill="#eceef0" stroke="rgba(22,24,29,.25)"/></svg>`;
      case 'serial':return `<svg viewBox="0 0 28 22">${b}fill="#fff" stroke="rgba(22,24,29,.25)"/><text x="14" y="15" text-anchor="middle" font-size="8" font-family="ui-monospace,monospace" fill="${INK}">123</text></svg>`;
      case 'preprint':return `<svg viewBox="0 0 28 22">${b}fill="#fff" stroke="rgba(22,24,29,.25)"/>${rr(3,3,5,16,OR)}</svg>`;
      case 'colour1':return `<svg viewBox="0 0 28 22">${b}fill="#fff" stroke="rgba(22,24,29,.25)"/>${rr(7,8,14,3,OR)}${rr(7,13,10,3,OR)}</svg>`;
      case 'multi':return `<svg viewBox="0 0 28 22">${b}fill="#fff" stroke="rgba(22,24,29,.25)"/>${rr(7,8,14,3,OR)}${rr(7,13,10,3,'#2f7de1')}</svg>`;
      default:return `<svg viewBox="0 0 28 22">${b}fill="#fff" stroke="rgba(22,24,29,.3)" stroke-dasharray="3 2"/></svg>`;
    }
  }
  if(f==='shape'){
    const s={rect:'<rect x="4" y="5" width="20" height="13" rx="1"/>',rounded:'<rect x="4" y="5" width="20" height="13" rx="4"/>',oval:'<ellipse cx="14" cy="11" rx="10" ry="7"/>',round:'<circle cx="14" cy="11" r="8"/>',
      dumbbell:'<path d="M3 7h6v3h10V7h6v8h-6v-3H9v3H3z"/>',strip:'<rect x="2" y="8" width="24" height="6" rx="1"/>',custom:'<path d="M7 19V10q0-3 3-3h1q3-4 6 0h1q3 0 3 3v9z"/>'}[k]||'';
    return `<svg viewBox="0 0 28 22" fill="#fff" stroke="${INK}" stroke-width="1.3">${s}</svg>`;
  }
  if(f==='glue')return `<svg viewBox="0 0 28 22"><rect x="2.5" y="2.5" width="23" height="17" rx="3" fill="#f1e4bd" stroke="rgba(22,24,29,.2)"/>${dots(3,3,22,16,k==='strong'?6:k==='remov'?3:5,k==='strong'?4:k==='remov'?2:3,1,'#b7953f')}</svg>`;
  if(f==='supply'){
    if(k==='roll')return `<svg viewBox="0 0 28 22" fill="none" stroke="${INK}" stroke-width="1.3"><circle cx="9" cy="11" r="7" fill="#fff"/><circle cx="9" cy="11" r="2.5"/><path d="M9 4h15v14H9" fill="#fff"/><path d="M16 7v8M21 7v8" stroke-opacity=".4"/></svg>`;
    return `<svg viewBox="0 0 28 22" fill="#fff" stroke="${INK}" stroke-width="1.2"><rect x="6" y="2" width="16" height="19" rx="1.5"/><path d="M9 6h4v3H9zM15 6h4v3h-4zM9 11h4v3H9zM15 11h4v3h-4z" stroke-opacity=".55"/></svg>`;
  }
  return '';
}

/* ---------- where it's used ---------- */
$$('.lay').forEach(s=>{s.innerHTML=layer(s.dataset.l,s.dataset.k)});
$$('[data-bench]').forEach(bn=>{
  const tabs=$$('[role="tab"]',bn),panels=tabs.map(t=>document.getElementById(t.getAttribute('aria-controls')));
  const sel=(i,focus)=>{tabs.forEach((t,j)=>{const on=i===j;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;panels[j].hidden=!on;panels[j].classList.toggle('in',on)});
    if(focus)tabs[i].focus();
    const tb=tabs[i].parentElement;if(tb.scrollWidth>tb.clientWidth){const r=tabs[i];tb.scrollTo({left:r.offsetLeft-16,behavior:RM?'auto':'smooth'})}};
  tabs.forEach((t,i)=>{t.addEventListener('click',()=>sel(i));
    t.addEventListener('keydown',e=>{const n=tabs.length;let k=null;if(e.key==='ArrowRight'||e.key==='ArrowDown')k=(i+1)%n;else if(e.key==='ArrowLeft'||e.key==='ArrowUp')k=(i-1+n)%n;else if(e.key==='Home')k=0;else if(e.key==='End')k=n-1;if(k!==null){e.preventDefault();sel(k,true)}})});
  if(!RM&&'IntersectionObserver' in window){panels[0].classList.remove('in');const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){const p=panels.find(x=>!x.hidden);if(p){p.classList.remove('in');void p.offsetWidth;p.classList.add('in')}io.disconnect()}}),{threshold:.3});io.observe(bn)}
});

/* ---------- options ---------- */
$$('.osw').forEach(s=>{s.innerHTML=swatch(s.dataset.f,s.dataset.k)});
$$('[data-build-range]').forEach(b=>{
  const form=$('.bopts',b),pv=$('.pv',b),sum=$('.psum',b),q=$('.pact .btn',b),wa=$('.pact .walink',b),range=b.dataset.buildRange,rname=b.dataset.rangeName;
  const val=n=>{const r=$(`input[name="${n}"]:checked`,form);return r?{k:r.value,n:r.dataset.name}:{k:'',n:''}};
  const upd=(anim)=>{
    const o={stock:val('stock'),finish:val('finish'),shape:val('shape'),glue:val('glue'),supply:val('supply')};
    pv.innerHTML=flat({range,stock:o.stock.k,finish:o.finish.k,shape:o.shape.k,supply:o.supply.k});
    if(anim&&!RM){pv.classList.remove('swap');void pv.offsetWidth;pv.classList.add('swap')}
    const fin=o.finish.k==='none'?'no finish':o.finish.n.toLowerCase();
    const txt=`${o.stock.n}, ${o.shape.n.toLowerCase()}, ${fin}, ${o.glue.n.toLowerCase()} adhesive, supplied as ${o.supply.n.toLowerCase()}.`;
    sum.textContent=txt;
    q.dataset.build=`${rname}: ${txt}`;
    wa.href='https://wa.me/'+WA+'?text='+encodeURIComponent(`Hello, I would like a quote for ${rname.toLowerCase()}. Build: ${txt} My label size and quantity: `);
  };
  form.addEventListener('change',()=>upd(true));upd(false);
});

/* ---------- carry the chosen build into the quote form ---------- */
document.addEventListener('click',e=>{const a=e.target.closest('[data-build]');if(a&&a.dataset.build){try{sessionStorage.setItem('skvl-build',a.dataset.build)}catch(x){}}},true);
$$('form.form').forEach(f=>{const m=f.elements.message;let v='';try{v=sessionStorage.getItem('skvl-build')||'';sessionStorage.removeItem('skvl-build')}catch(x){}
  if(m&&v&&!m.value.trim())m.value='Build: '+v+'\nSize: \nQuantity: '});

/* ---------- ready stock: a list with pictures ---------- */
const list=$('#slist');
if(list){
  const live=$('.live'),liveTx=$('.live span'),count=$('.scount'),q=$('#sq'),only=$('#sin'),empty=$('.sempty');
  const chips=$$('.gchip');let group='',items=[];
  let G=[];try{G=JSON.parse($('#stock-groups').textContent)}catch(e){}
  const ORDER=G.length?G.map(g=>g.name):['Paper labels','Thermal labels','Colour stickers','Polyester labels','Jewellery tags','Tags','Ribbons and rolls'];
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
  /* a small drawing of each item: shape to proportion, colour and border from its name */
  const thumb=(it,big)=>{
    const id='th'+(++uid),t=(it.type||'').toLowerCase(),gname=it.group,W=big?200:76,H=big?150:56;
    let defs='',body='';
    if(gname==='Ribbons and rolls'){
      const rib=/ribbon/.test(t),col=rib?'#1d1f24':'#f4b6cc',edge=rib?'#000':'#d58aa6';
      const cx=W*.36,cy=H*.5,r=H*.34;
      body=`<rect x="${cx}" y="${cy-r}" width="${W*.42}" height="${2*r}" fill="${col}"/><ellipse cx="${cx+W*.42}" cy="${cy}" rx="${r*.38}" ry="${r}" fill="${edge}"/><ellipse cx="${cx}" cy="${cy}" rx="${r*.38}" ry="${r}" fill="${rib?'#3a3d44':'#fbd6e3'}" stroke="${edge}" stroke-width="1"/><ellipse cx="${cx}" cy="${cy}" rx="${r*.14}" ry="${r*.36}" fill="#d9cfbf"/>`
        +(rib?`<path d="M${cx+W*.42} ${cy+r*.2} q${W*.1} ${r*.3} ${W*.16} ${r*.9}" stroke="#1d1f24" stroke-width="${big?6:3}" fill="none"/>`:'');
      return `<svg viewBox="0 0 ${W} ${H}" aria-hidden="true" focusable="false">${body}</svg>`;
    }
    let [w,h]=dims(it.size);if(!w||!h){w=50;h=25}
    const dumb=gname==='Jewellery tags'&&w/h>3.2;
    const sc=Math.min((W-14)/w,(H-14)/h,big?3:1.4);let bw=w*sc,bh=h*sc;
    const x=(W-bw)/2,y=(H-bh)/2;
    let fill='#fff',stroke='rgba(22,24,29,.28)',border='';
    if(/red/.test(t))fill='#d9443a';else if(/yellow/.test(t))fill='#f5c542';
    else if(/colour/.test(t)&&!/border/.test(t)){defs+=`<linearGradient id="${id}m" x1="0" x2="1"><stop offset="0" stop-color="#f6a6c4"/><stop offset=".33" stop-color="#f6a6c4"/><stop offset=".33" stop-color="#f5d65b"/><stop offset=".66" stop-color="#f5d65b"/><stop offset=".66" stop-color="#9fd6a0"/><stop offset="1" stop-color="#9fd6a0"/></linearGradient>`;fill=`url(#${id}m)`}
    if(/gold foil border/.test(t)){defs+=grad(id+'g',PAL.gold);border=`url(#${id}g)`}
    else if(/grey border/.test(t))border='#9aa0a6';else if(/pink border/.test(t))border='#ef7fae';else if(/maroon border/.test(t))border='#7a1f2b';
    else if(/colour border/.test(t))border=OR;else if(/border/.test(t))border='#5d636d';
    const bwid=Math.max(1.6,Math.min(bw,bh)*.12);
    let shape;
    if(dumb){const lw=bw*.36,nh=bh*.36;shape=`M${x} ${y}h${lw}v${(bh-nh)/2}h${bw-2*lw}v${-(bh-nh)/2}h${lw}v${bh}h${-lw}v${-(bh-nh)/2}h${-(bw-2*lw)}v${(bh-nh)/2}h${-lw}z`}
    else{const r=Math.min(3,bh*.15);shape=`M${x+r} ${y}h${bw-2*r}a${r} ${r} 0 0 1 ${r} ${r}v${bh-2*r}a${r} ${r} 0 0 1 ${-r} ${r}h${-(bw-2*r)}a${r} ${r} 0 0 1 ${-r} ${-r}v${-(bh-2*r)}a${r} ${r} 0 0 1 ${r} ${-r}z`}
    const onLiner=gname!=='Tags';
    const gap=Math.max(3,bh*.12);
    const liner=onLiner?`<rect x="0" y="${(y-gap).toFixed(1)}" width="${W}" height="${(bh+2*gap).toFixed(1)}" fill="#ecdfc0"/>`+
      `<path d="${shape}" transform="translate(${(bw+gap).toFixed(1)} 0)" fill="${fill}" stroke="${stroke}" opacity=".55"/><path d="${shape}" transform="translate(${(-bw-gap).toFixed(1)} 0)" fill="${fill}" stroke="${stroke}" opacity=".55"/>`:'';
    body=`<path d="${shape}" fill="${fill}" stroke="${stroke}" stroke-width="1"/>`;
    if(border)body+=`<path d="${shape}" fill="none" stroke="${border}" stroke-width="${bwid*2}" clip-path="url(#${id}c)"/>`;
    if(/polyester|synthetic/.test(t)||gname==='Polyester labels')body+=`<path d="M${x+bw*.2} ${y} l${bw*.12} 0 l${-bw*.2} ${bh} l${-bw*.12} 0z" fill="#fff" opacity=".55" clip-path="url(#${id}c)"/>`;
    if(/hole/.test(t))body+=`<circle cx="${x+bw/2}" cy="${y+Math.min(bh*.16,9)+2}" r="${Math.max(1.6,Math.min(bw,bh)*.06)}" fill="#f5f5f3" stroke="rgba(22,24,29,.35)"/>`;
    if(/barcode|thermal/.test(t)&&bw>24)body+=`<g opacity=".85">${bars(x+bw*.2,y+bh*.25,bw*.6,bh*.45)}</g>`;
    return `<svg viewBox="0 0 ${W} ${H}" aria-hidden="true" focusable="false"><defs>${defs}<clipPath id="${id}c"><path d="${shape}"/></clipPath><filter id="${id}s"><feDropShadow dx="0" dy="1" stdDeviation="1.2" flood-opacity=".18"/></filter></defs>${liner}<g filter="url(#${id}s)">${body}</g></svg>`;
  };
  const row=(it,i)=>{
    const li=document.createElement('li');li.className='srow';li.dataset.s=it.s;li.style.setProperty('--i',Math.min(i,24));
    const msg=`Hello, is ${it.size} ${it.type.toLowerCase()} in stock? I need: `;
    li.innerHTML=`<span class="pic">${thumb(it)}</span><span class="sz"></span><span class="ty"></span><span class="st"></span><a class="ask" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2z"/></svg><span>Ask on WhatsApp</span></a>`;
    $('.sz',li).textContent=it.size;$('.ty',li).textContent=it.type;$('.st',li).textContent=ST[it.s];
    const a=$('.ask',li);a.href='https://wa.me/'+WA+'?text='+encodeURIComponent(msg);a.setAttribute('aria-label',`Ask on WhatsApp about ${it.size} ${it.type}`);
    return li};
  const render=()=>{
    const v=norm(q.value||''),hide=only.checked;
    const L=items.filter(it=>(!group||it.group===group)&&(!hide||it.s!=='out')&&(!v||norm(it.size+' '+it.type+' '+it.group).includes(v)||norm(it.size).replace(/ /g,'').includes(v.replace(/ /g,''))));
    list.textContent='';
    const groups=[...new Set(items.map(i=>i.group))].sort((a,b)=>(ORDER.indexOf(a)+99)%99-(ORDER.indexOf(b)+99)%99);
    let n=0;
    groups.forEach(g=>{const its=L.filter(i=>i.group===g);if(!its.length)return;
      const info=G.find(x=>x.name===g)||{name:g,img:'',alt:'',line:''};
      const sec=document.createElement('section');sec.className='sgroup2';sec.id=encodeURIComponent(g);
      const head=document.createElement('header');head.className='sgh';
      const fig=document.createElement('figure');
      if(info.img){const im=document.createElement('img');im.src=info.img;im.alt=info.alt;im.width=360;im.height=270;im.loading='lazy';im.decoding='async';fig.appendChild(im)}
      else{fig.className='art';fig.innerHTML=thumb({size:'50 × 76 mm',type:'synthetic tag with hole',group:g},true)}
      const tx=document.createElement('div');const h=document.createElement('h3');h.textContent=g;
      const sm=document.createElement('small');sm.textContent=its.length+(its.length>1?' sizes':' size');
      const p=document.createElement('p');p.textContent=info.line;tx.append(h,sm,p);head.append(fig,tx);
      const ul=document.createElement('ul');ul.className='srows';
      const hd=document.createElement('li');hd.className='srow shd';hd.setAttribute('aria-hidden','true');hd.innerHTML='<span>Label</span><span>Size</span><span>Type</span><span>Stock</span><span></span>';ul.appendChild(hd);
      its.forEach(it=>ul.appendChild(row(it,n++)));
      sec.append(head,ul);list.appendChild(sec)});
    empty.hidden=L.length>0;
    const ins=L.filter(i=>i.s==='in').length,low=L.filter(i=>i.s==='low').length,out=L.filter(i=>i.s==='out').length;
    count.textContent=!L.length?'No sizes match':(ins||low||out)?`${L.length} sizes shown: ${ins} in stock${low?`, ${low} low`:''}${out?`, ${out} out of stock`:''}`:`${L.length} sizes on our list`;
    chips.forEach(c=>{const g=c.dataset.g,k=items.filter(i=>!g||i.group===g).length;let b=$('b',c);if(!b){b=document.createElement('b');c.appendChild(b)}b.textContent=k;c.hidden=!!g&&!k});
  };
  const start=(data,state)=>{
    items=data.map(it=>({...it,_w:dims(it.size)})).sort((a,b)=>((ORDER.indexOf(a.group)+99)%99)-((ORDER.indexOf(b.group)+99)%99)||a._w[0]-b._w[0]||a._w[1]-b._w[1]);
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
  fetch(list.dataset.src+'&t='+Date.now(),{signal:ctl?ctl.signal:undefined,cache:'no-store'})
    .then(r=>{if(!r.ok)throw new Error(r.status);return r.text()})
    .then(t=>{clearTimeout(to);const d=fromCsv(t);if(!d.length)throw new Error('no rows');start(d,'live')})
    .catch(()=>{clearTimeout(to);start(snap(),'saved')});
}
})();
