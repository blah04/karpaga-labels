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
