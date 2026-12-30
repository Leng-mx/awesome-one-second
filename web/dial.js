'use strict';

// The positions on the rim are proportional to log10(milliseconds).
// One tick per project, with staggered rings to separate close timings.
function timeDial({$, items, change, press, format, motion}) {
  const dial = $('dial'), canvas = $('face'), ctx = canvas.getContext('2d');
  const ticks = items.slice().sort((a,b) => a.ms - b.ms);
  const buttons = document.querySelectorAll('[data-ms]');
  const start = Math.PI * 0.73, sweep = Math.PI * 1.54;
  const angle = ms => start + sweep * (Math.log10(ms || 10000) + 2) / 6;
  let goal = start + sweep, needle = goal, value = 0, pointer = null;
  let obscured=false;
  let frame = 0, then = 0, phase = 0, visible = true, palette;
  const scale = Math.min(2.5,window.devicePixelRatio || 1);
  canvas.width = canvas.height = Math.round(336 * scale);
  ctx.setTransform(canvas.width/336,0,0,canvas.height/336,canvas.width/2,canvas.height/2);
  function ink() {
    const style = getComputedStyle(dial);
    palette = ['--blue','--orange','--dark','--rule','--paper'].map(t => style.getPropertyValue(t));
  }
  function spoke(a,r1,r2,w,color,alpha=1) {
    ctx.beginPath();
    ctx.moveTo(r1*Math.cos(a),r1*Math.sin(a));
    ctx.lineTo(r2*Math.cos(a),r2*Math.sin(a));
    ctx.lineWidth = w;
    ctx.strokeStyle = color;
    ctx.globalAlpha = alpha;
    ctx.stroke();
  }
  function arc(r,end,w,color,alpha) {
    ctx.beginPath();
    ctx.arc(0,0,r,start,end);
    ctx.strokeStyle = color;
    ctx.lineWidth = w;
    ctx.globalAlpha = alpha;
    ctx.stroke();
  }
  function draw(now) {
    frame = 0;
    if (document.hidden || !visible || obscured) return;
    if (!motion.matches && now - then < 30 && pointer == null) { wake(); return; }
    const elapsed = Math.min(80,Math.max(0,now-then));
    then = now;
    if (!motion.matches) phase += elapsed * 0.00048;
    needle = pointer != null || motion.matches ? goal : needle + (goal-needle)*0.28;
    if (Math.abs(goal-needle)<.001) needle=goal;
    const [blue,orange,ink,rule,paper] = palette;
    ctx.clearRect(-168,-168,336,336);
    // An engraved, moving interference pattern sits inside the data ring.
    ctx.lineWidth=1.1;
    ctx.strokeStyle=blue;
    for (let j=0; j<64; j++) {
      const a=j*Math.PI/32;
      const m=Math.sin(3*a+phase), r=93+m*6+Math.cos(a-phase)*5;
      ctx.globalAlpha=.48+.22*Math.cos(2*a-phase);
      ctx.beginPath();
      ctx.ellipse(Math.cos(a)*85,Math.sin(a)*85,r*.34,42+6*Math.cos(4*a+phase),a+.73+.38*m,0,2*Math.PI);
      ctx.stroke();
    }
    ctx.globalAlpha=1;
    ctx.fillStyle=paper;
    ctx.beginPath(); ctx.arc(0,0,62,0,Math.PI*2); ctx.fill();
    for (let j=0;j<=120;j++) {
      const a=start+sweep*j/120;
      spoke(a,j%10?147:144,j%10?151:155,j%10 ? .9 : 1.5,ink,j%10 ? .39 : .74);
    }
    arc(141,start+sweep,1.5,rule,1);
    arc(141,needle,2.5,blue,1);
    let last=0, tier=0;
    for (const row of ticks) {
      const a=angle(row.ms);
      tier = a-last < .018 ? (tier+1)%6 : 0;
      spoke(a,136,129-tier*2.5,1.6,blue,a<=needle+.001 ? .94 : .17);
      last = a;
    }
    const cx=Math.cos(needle), cy=Math.sin(needle);
    spoke(needle,70,159,2.3,orange);
    for (const [r,color] of [[10.6,paper],[8.3,orange],[2.7,paper]]) {
      ctx.fillStyle=color;ctx.beginPath();ctx.arc(cx*141,cy*141,r,0,2*Math.PI);ctx.fill();
    }
    if (!motion.matches) wake();
  }
  function wake() {
    if (!frame && visible && !obscured && !document.hidden) frame=requestAnimationFrame(draw);
  }
  function render(ms,count,total,range) {
    value=+ms || 0;
    goal=angle(value);
    const label=({cross:'≤ 1 s',mid:'1–3 s',long:'> 3 s'})[range] || (value ? format(value) : 'All');
    $('reading').textContent=label;
    $('reading').classList.toggle('small',label.length>5);
    $('inside').textContent=count+' / '+total;
    dial.setAttribute('aria-valuenow',String(value||10000));
    dial.setAttribute('aria-valuetext',(value || range ? label : 'All times')+', '+count+' matching');
    for (const btn of buttons) press(btn,(!range || range==='fast') && +btn.dataset.ms===value);
    wake();
  }
  function apply(ms) {
    const v = ms>=10000 ? '' : String(+Math.max(.01,ms).toPrecision(2));
    change('budget',v === '10000' ? '' : v);
  }
  function point(e) {
    const box=dial.getBoundingClientRect();
    const x=e.clientX-box.x-box.width/2, y=e.clientY-box.y-box.height/2;
    if (Math.hypot(x,y)<box.width*.13) return;
    let a=Math.atan2(y,x);
    if (a<Math.PI/2) a+=2*Math.PI;
    const step=Math.max(0,Math.min(1,(a-start)/sweep));
    apply(step>.99?10000:Math.pow(10,-2+step*6));
  }
  dial.addEventListener('pointerdown',e=>{
    if (e.button!==0 || pointer!=null) return;
    dial.setPointerCapture(e.pointerId);
    pointer=e.pointerId;
    dial.classList.add('turning');
    point(e);
  });
  dial.addEventListener('pointermove',e=>{if(pointer===e.pointerId) point(e);});
  dial.addEventListener('lostpointercapture',e=>{
    if (e.pointerId===pointer) {pointer=null; dial.classList.remove('turning');}
  });
  dial.addEventListener('keydown',e=>{
    const step={ArrowLeft:-.05,ArrowDown:-.05,ArrowRight:.05,ArrowUp:.05,PageUp:1,PageDown:-1};
    if (e.key==='Home') apply(.01);
    else if(e.key==='End') apply(10000);
    else if(Object.hasOwn(step,e.key)) apply((value||10000)*10**step[e.key]);
    else return;
    e.preventDefault();
  });
  for (const btn of buttons) btn.addEventListener('click',()=>change('budget',btn.dataset.ms));
  const observer=new IntersectionObserver(entries=>{visible=entries[0].isIntersecting; wake();});
  observer.observe(dial);
  const modals=new MutationObserver(()=>{
    obscured=!!document.querySelector('dialog[open]');
    wake();
  });
  for (const dialog of document.querySelectorAll('dialog')) modals.observe(dialog,{attributes:true,attributeFilter:['open']});
  motion.addEventListener('change',wake);
  document.addEventListener('visibilitychange',wake);
  ink();wake();
  return {render,recolor(){ink();wake();}};
}
