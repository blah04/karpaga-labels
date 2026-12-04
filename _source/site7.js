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
