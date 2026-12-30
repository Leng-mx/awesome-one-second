'use strict';

function comparisonDesk({$, el, byId, scopes, edition, link, press, toast, saveURL, motion, format}) {
  const dialog=$('comparison');
  let chosen=[], playing=false, realTime=false, playhead=1, frame=0, origin=0;
  let lanes=[], span=1000, copied;
  const MAX=3;
  function label(button,r) {
    const checked=chosen.includes(r.id);
    press(button,checked);
    button.title=checked?'Remove '+r.name+' from comparison':'Compare '+r.name;
    button.setAttribute('aria-label',button.title);
    if (button.classList.contains('full')) button.textContent=checked?'Remove':'Compare';
  }
  function addCompare(r,full=false) {
    const button=el('button',full?'choose full':'choose');
    button.dataset.pick=r.id;
    if (!full) button.append($('compare-glyph').content.cloneNode(true));
    label(button,r);
    button.addEventListener('click',()=>toggle(r.id));
    return button;
  }
  function refresh() {
    document.querySelectorAll('button[data-pick]').forEach(button=>label(button,byId.get(button.dataset.pick)));
    const tray=$('tray');
    tray.hidden=chosen.length===0;
    document.body.classList.toggle('has-tray',!tray.hidden);
    $('tray-count').textContent=chosen.length+' / '+MAX;
    $('tray-items').replaceChildren(...chosen.map(id=>{
      const button=el('button','tray-item',byId.get(id).name+' ×');
      button.title='Remove '+byId.get(id).name;
      button.setAttribute('aria-label',button.title);
      button.addEventListener('click',()=>toggle(id));
      return button;
    }));
    $('open-compare').disabled=chosen.length<2;
    $('open-compare').textContent=chosen.length<2?'Pick one more':'Compare '+chosen.length+' →';
  }
  function toggle(id) {
    if (chosen.includes(id)) chosen=chosen.filter(i=>i!==id);
    else if (chosen.length===MAX) {toast('Remove a project to compare another.');return;}
    else chosen.push(id);
    refresh();saveURL();
  }
  function timeAt(fraction) {
    playhead=Math.max(0,Math.min(1,fraction));
    const t=span*playhead;
    $('clock').textContent=format(t);
    $('scrub').value=String(Math.round(playhead*10000));
    $('scrub').setAttribute('aria-valuetext',format(t)+' elapsed');
    for (const {bar,trail,r} of lanes) {
      bar.style.transform='scaleX('+Math.min(1,t/r.ms)+')';
      trail.classList.toggle('complete',t>=r.ms);
    }
  }
  function stop() {
    playing=false;cancelAnimationFrame(frame);
    $('run').textContent=playhead>=1?'Replay':playhead>0?'Resume':'Play';
  }
  function duration() { return realTime ? span : 3000; }
  function tick(now) {
    if (!playing || !dialog.open) return;
    timeAt((now-origin)/duration());
    if (playhead>=1) stop();
    else frame=requestAnimationFrame(tick);
  }
  function play() {
    if (playhead>=1) timeAt(0);
    playing=true;
    origin=performance.now()-playhead*duration();
    $('run').textContent='Pause';
    frame=requestAnimationFrame(tick);
  }
  function build() {
    const rows=chosen.map(id=>byId.get(id));
    span=Math.max(...rows.map(r=>r.ms));
    lanes=rows.map(r=>{
      const name=el('b','',r.name);
      const trail=el('div','track');
      const duration=el('div','duration');
      duration.style.width=100*r.ms/span+'%';
      const bar=el('div','progress');
      duration.append(bar);trail.append(duration);
      if (span>1000) {
        const mark=el('i','gate');
        mark.style.left=100000/span+'%';
        mark.title='One second';
        trail.append(mark);
      }
      const lane=el('div','lane');
      lane.append(name,trail,el('strong','',r.after));
      return {r,bar,lane,trail};
    });
    $('tracks').replaceChildren(...lanes.map(v=>v.lane));
    const table=$('paired');
    table.replaceChildren();
    const head=table.createTHead().insertRow();
    head.append(el('th','','Project'));
    for (const r of rows) head.append(el('th','',r.name));
    const body=table.createTBody();
    const entries=[
      ['Workload',r=>r.task],['Scope',r=>scopes[r.scope]+' · '+r.timing.toLowerCase()],
      ['Baseline',r=>r.baseline+(r.before_ms!=null?' · '+r.prior:'')],['Result',r=>r.after],
      ['Setup',r=>r.setup],['Method',r=>r.method],['Trade-offs',r=>r.caveat],
      ['Evidence',r=>link(r.source.location,r.source.evidence)]
    ];
    for (const [name,get] of entries) {
      const tr=body.insertRow(), title=el('th','',name);
      title.scope='row';tr.append(title);
      for (const r of rows) {
        const cell=tr.insertCell();
        cell.dataset.project=r.name;
        cell.append(get(r));
      }
    }
    table.style.setProperty('--cols',rows.length);
    $('rate').textContent=realTime?'Real time':'Fit to 3 s';
    press($('rate'),realTime);
    timeAt(1);stop();
  }
  function show(ids=chosen,animate=true) {
    if (ids.length<2) return;
    chosen=ids.slice(0,MAX);
    refresh();build();
    if (!dialog.open) dialog.showModal();
    dialog.scrollTop=0;
    dialog.querySelector('.table-scroll').scrollLeft=0;
    if (animate && !motion.matches) play();
    saveURL();
  }
  function close() {
    stop();
    if (dialog.open) dialog.close();
  }
  dialog.querySelector('.close').addEventListener('click',close);
  dialog.addEventListener('click',e=>{if (e.target===dialog) close();});
  dialog.addEventListener('close',()=>{stop();saveURL();});
  $('run').addEventListener('click',()=>playing?stop():play());
  $('scrub').addEventListener('input',e=>{timeAt(+e.target.value/10000);stop();});
  $('rate').addEventListener('click',()=>{
    realTime=!realTime;press($('rate'),realTime);
    $('rate').textContent=realTime?'Real time':'Fit to 3 s';
    if (playing) origin=performance.now()-playhead*duration();
  });
  $('empty-tray').addEventListener('click',()=>{chosen=[];refresh();saveURL();});
  $('open-compare').addEventListener('click',()=>show());
  $('show-demo').addEventListener('click',()=>show(['45186','29510','spansfm']));
  $('copy-compare').addEventListener('click',async()=>{
    const url=edition.website+'#compare='+chosen.join(',');
    try {
      await navigator.clipboard.writeText(url);
      $('copy-compare').textContent='Copied';
      clearTimeout(copied);
      copied=setTimeout(()=>$('copy-compare').textContent='Copy link',1800);
    } catch { window.prompt('Comparison link',url); }
  });
  motion.addEventListener('change',()=>{if (motion.matches) stop();});
  return {
    addCompare,
    restore(params) {
      const ids=(params.get('compare')||params.get('queue')||'').split(',');
      chosen=[...new Set(ids.filter(id=>byId.has(id)))].slice(0,MAX);
      refresh();
      if (!params.has('film') && params.has('compare') && chosen.length>1) show(chosen,false);
      else close();
    },
    save(params) {
      if (chosen.length) params.set(dialog.open?'compare':'queue',chosen.join(','));
    },
    clear(){chosen=[];refresh();}
  };
}
