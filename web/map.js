'use strict';

// Coordinates in the share link are fractions of the log axes, independent of viewport size.
// A separate row below the axes keeps results without a timed baseline visible.
function latencyMap({$, el, items, addCompare, openProject, change, motion}) {
  const plot=$('plot'), ctx=plot.getContext('2d'), tip=$('plot-tip');
  const normalize = r => [(Math.log10(r.ms)+2)/6, r.before_ms==null ? 1.105 : 1-Math.log10(r.before_ms)/8];
  let elapsed=null, sweepFrame=0, resetTimer=0;
  const position = new Map(items.map(r=>[r.id,normalize(r)]));
  const clamp = (v,max=1) => Math.max(0,Math.min(v,max));
  const inside = (v,lo,hi) => v>=lo && v<=hi;
  function inBox(r,bounds) {
    if (!bounds) return true;
    const [x,y]=position.get(r.id);
    return inside(x,bounds[0],bounds[2]) && inside(y,bounds[1],bounds[3]);
  }
  function parse(raw) {
    if (!raw || !/^[\d.,]+$/.test(raw)) return null;
    const values=raw.split(',').map(Number);
    if (values.length!==4 || !values.every(Number.isFinite)) return null;
    const [x,y,x2,y2]=values;
    return x>=0 && y>=0 && x<x2 && y<y2 && x2<=1 && y2<=1.16 ? values : null;
  }
  let active='29510', hover='', rows=[], visible=[], bounds=null, drag=null, moved=false;
  let w=0,h=0,ox=0,oy=0,dx=0,dy=0,points=[],drawId=0;
  const X=n=>ox+dx*n, Y=n=>oy+dy*n;
  function line(x1,y1,x2,y2,color,width=1,dash=[]) {
    ctx.strokeStyle=color;ctx.lineWidth=width;ctx.setLineDash(dash);
    ctx.beginPath();ctx.moveTo(x1,y1);ctx.lineTo(x2,y2);ctx.stroke();ctx.setLineDash([]);
  }
  function label(text,x,y,c,align='center',size=11) {
    ctx.fillStyle=c;ctx.textAlign=align;ctx.font=size+'px ui-monospace, "Liberation Mono", monospace';
    ctx.fillText(text,x,y);
  }
  function resize() {
    if ($('map').hidden) return;
    const r=plot.getBoundingClientRect();
    if (!r.width) return;
    w=r.width;h=r.height;
    const scale=Math.min(2.5,window.devicePixelRatio||1);
    plot.width=Math.round(w*scale);plot.height=Math.round(h*scale);
    ctx.setTransform(plot.width/w,0,0,plot.height/h,0,0);
    ox=w<455?52:68;oy=29;dx=w-ox-15;dy=(h-82)/1.16;
    draw();
  }
  function tally() {
    const ms=elapsed==null ? 1000 : Math.floor(elapsed);
    const n=visible.filter(r=>r.ms<=ms).length;
    $('sweep-count').textContent=n+' / '+visible.length+' ≤ '+(ms===1000?'1 s':ms+' ms');
    $('sweep').disabled=!visible.length;
  }
  function cancelSweep() {
    clearTimeout(resetTimer);
    cancelAnimationFrame(sweepFrame);
    elapsed=null;
    $('sweep').textContent='▶ Play 1 s';
    tally();
  }
  function playSweep() {
    cancelAnimationFrame(drawId);
    if (elapsed!=null) {cancelSweep();draw();return;}
    const start=performance.now();
    function step(now) {
      elapsed=motion.matches ? 1000 : Math.min(1000,Math.max(0,now-start));
      $('sweep').textContent=elapsed<1000?'■ Stop':'× Reset';
      tally();
      draw();
      if (elapsed<1000) sweepFrame=requestAnimationFrame(step);
      else resetTimer=setTimeout(()=>{cancelSweep();draw();},2400);
    }
    step(start);
  }
  $('sweep').addEventListener('click',playSweep);
  function draw(progress=1) {
    if (!w || $('map').hidden) return;
    const theme=getComputedStyle(plot);
    const [ink,muted,blue,green,orange,rule,paper]=['--dark','--mid','--blue','--other','--orange','--rule','--light'].map(k=>theme.getPropertyValue(k));
    ctx.clearRect(0,0,w,h);
    // The shaded region is the part of the plot that crosses the one-second threshold.
    ctx.fillStyle=blue;ctx.globalAlpha=.047;
    ctx.fillRect(ox,oy,dx*5/6,dy*5/8);ctx.globalAlpha=1;
    const small=w<510;
    for (const [n,name] of [[1,'1 ms'],[1e2,'100 ms'],[1e3,'1 s'],[1e4,'10 s'],[1e5,'100 s'],[1e6,'1,000 s'],[1e7,'10k s'],[1e8,'100k s']]) {
      const y=Y(1-Math.log10(n)/8);
      line(ox,y,X(1),y,n===1000?orange:rule,1,n===1000?[4,4]:[]);
      label(name,ox-8,y+3.5,n===1000?orange:muted,'right',small?9:11);
    }
    for (const [i,name] of ['10 µs','100 µs','1 ms','10 ms','100 ms','1 s','10 s'].entries()) {
      const x=X(i/6);
      line(x,Y(0),x,Y(1.16),i===5?orange:rule,1,i===5?[4,4]:[]);
      if (!(small && [1,3,6].includes(i))) label(name,x,h-33,i===5?orange:muted,i===6?'right':'center',small?10:11);
    }
    label('Baseline ↑',ox,16,ink,'left');
    label('Result →',X(1),h-8,ink,'right');
    line(ox,Y(1.052),X(1),Y(1.052),rule,1,[2,3]);
    label('No prior',ox-8,Y(1.105)+4,muted,'right',small?9:11);
    if (elapsed!=null) {
      const end=X((Math.log10(Math.max(elapsed,.01))+2)/6);
      ctx.fillStyle=blue;ctx.globalAlpha=.07;
      ctx.fillRect(ox,oy,end-ox,dy*1.16);ctx.globalAlpha=1;
      line(end,oy,end,Y(1.16),blue,2);
    }
    points=[];
    const selection=moved && drag ? currentBounds() : bounds;
    for (const [i,row] of rows.entries()) {
      const [tx,ty]=position.get(row.id);
      const x=X(tx), y=Y(ty);
      const on=inBox(row,selection);
      const selected=row.id===(hover||active);
      const color=row.scope==='Task'?blue:green;
      const anim=Math.min(1,Math.max(0,progress*1.65-.6*(i%17)/16));
      const age=elapsed==null ? Infinity : elapsed-row.ms;
      if (on && age>=0 && age<180 && !motion.matches) {
        ctx.globalAlpha=.58*(1-age/180);
        ctx.beginPath();ctx.arc(x,y,4+age/14,0,Math.PI*2);
        ctx.strokeStyle=color;ctx.lineWidth=2;ctx.stroke();
      }
      ctx.globalAlpha=(on && age>=0 ? (selected?1:.79) : .11)*anim;
      const radius=(selected?5.4:small?3.1:4.3)*(.6+.4*anim);
      ctx.beginPath();ctx.arc(x,y+12*(1-anim),radius,0,2*Math.PI);
      ctx.fillStyle=color;ctx.fill();
      ctx.strokeStyle=paper;ctx.lineWidth=1;ctx.stroke();
      points.push({x,y,row,on});
    }
    ctx.globalAlpha=1;
    const chosen=points.find(p=>p.row.id===(hover||active));
    if (chosen && chosen.on && (elapsed==null || chosen.row.ms<=elapsed)) {
      const {x,y}=chosen;
      ctx.beginPath();ctx.arc(x,y,9.5,0,2*Math.PI);
      ctx.strokeStyle=ink;ctx.lineWidth=1.6;ctx.stroke();
    }
    if (selection) {
      const [x,y,x2,y2]=selection;
      ctx.fillStyle=blue;ctx.globalAlpha=.10;
      ctx.fillRect(X(x),Y(y),dx*(x2-x),dy*(y2-y));ctx.globalAlpha=1;
      ctx.strokeStyle=blue;ctx.lineWidth=1.4;
      ctx.strokeRect(X(x),Y(y),dx*(x2-x),dy*(y2-y));
    }
  }
  function detail() {
    const r=visible.find(r=>r.id===active);
    $('point').hidden=!r;
    if (!r) return;
    const summary=el('button','point-name');
    summary.append(el('b','',r.name+' ↗'),el('small','',r.task));
    summary.addEventListener('click',()=>openProject(r.id,true));
    const clock=el('span','point-time',r.before_ms!=null ? r.prior+' → '+r.after : r.after);
    const compare=addCompare(r,true);
    $('point').replaceChildren(summary,clock,compare);
    plot.setAttribute('aria-label','Latency map. '+r.name+', '+r.scope+', '+r.after+'.');
  }
  function display(isMap,all,area,enter) {
    cancelAnimationFrame(drawId);
    cancelSweep();
    $('map').hidden=!isMap;
    if (!isMap) return;
    rows=all;
    bounds=parse(area);
    $('reset-region').hidden=!bounds;
    visible=rows.filter(r=>inBox(r,bounds)).slice().sort((a,b)=>a.ms-b.ms);
    if (!visible.some(r=>r.id===active)) active=visible[0]?.id||'';
    hover='';tip.hidden=true;
    tally();detail();resize();
    if (enter && !motion.matches) {
      const start=performance.now();
      function drawFrame(t) {
        const p=clamp((t-start)/440);
        draw(1-(1-p)**2);
        if (p<1) drawId=requestAnimationFrame(drawFrame);
      }
      drawId=requestAnimationFrame(drawFrame);
    }
  }
  function where(e) {
    const r=plot.getBoundingClientRect();
    return [e.clientX-r.x,e.clientY-r.y];
  }
  function nearest(x,y,threshold) {
    let best,dist=threshold;
    for (const p of points) {
      if (!p.on || (elapsed!=null && p.row.ms>elapsed)) continue;
      const d=Math.hypot(p.x-x,p.y-y);
      if (d<dist){best=p;dist=d;}
    }
    return best;
  }
  function currentBounds() {
    const [x,y,x2,y2]=drag.coords;
    return [clamp((Math.min(x,x2)-ox)/dx),clamp((Math.min(y,y2)-oy)/dy,1.16),
      clamp((Math.max(x,x2)-ox)/dx),clamp((Math.max(y,y2)-oy)/dy,1.16)];
  }
  function choose(id) {
    active=id;hover='';tip.hidden=true;detail();draw();
  }
  plot.addEventListener('pointerdown',e=>{
    if (drag || e.button!==0) return;
    if (elapsed!=null) {cancelSweep();draw();}
    const [x,y]=where(e);
    cancelAnimationFrame(drawId);
    drag={id:e.pointerId,coords:[x,y,x,y]};
    moved=false;hover='';tip.hidden=true;
    plot.setPointerCapture(e.pointerId);
  });
  plot.addEventListener('pointermove',e=>{
    const [x,y]=where(e);
    if (drag) {
      if (drag.id!==e.pointerId) return;
      const [x1,y1]=drag.coords;
      drag.coords=[x1,y1,x,y];
      moved=moved||Math.hypot(x-x1,y-y1)>6;
      draw();
      return;
    }
    const p=nearest(x,y,15);
    hover=p?.row.id||'';
    tip.hidden=!p;
    if (p) {
      tip.textContent=p.row.name+'  ·  '+p.row.after;
      tip.style.left=Math.max(0,Math.min(w-tip.offsetWidth,x+12))+'px';
      tip.style.top=Math.max(0,y-tip.offsetHeight-9)+'px';
    }
    draw();
  });
  plot.addEventListener('pointerleave',()=>{hover='';tip.hidden=true;draw();});
  plot.addEventListener('pointerup',e=>{
    if (!drag || drag.id!==e.pointerId) return;
    const [x,y]=where(e);
    const box=currentBounds().map(v=>+v.toFixed(6));
    const brush=moved && box[2]>box[0] && box[3]>box[1];
    drag=null;moved=false;
    if (brush) change('area',box.join(','));
    else {
      const p=nearest(x,y,e.pointerType==='touch'?26:15);
      if (p) choose(p.row.id);
      else draw();
    }
  });
  plot.addEventListener('lostpointercapture',e=>{
    if (drag?.id===e.pointerId) {drag=null;moved=false;draw();}
  });
  plot.addEventListener('keydown',e=>{
    if (e.key==='Escape' && bounds) {e.stopPropagation();change('area','');return;}
    if (!visible.length) return;
    const i=visible.findIndex(r=>r.id===active);
    if (e.key==='Enter') {openProject(active,true);return;}
    if (!['ArrowLeft','ArrowRight','ArrowUp','ArrowDown','Home','End'].includes(e.key)) return;
    e.preventDefault();
    const shift=['ArrowLeft','ArrowUp'].includes(e.key)?-1:1;
    const n=e.key==='Home'?0:e.key==='End'?visible.length-1:(i+shift+visible.length)%visible.length;
    choose(visible[n].id);
  });
  $('reset-region').addEventListener('click',()=>change('area',''));
  new ResizeObserver(resize).observe(plot);
  return {display,parse,inBox,recolor:()=>draw()};
}
