'use strict';
(() => {
  const $ = id => document.getElementById(id);
  const {edition, items, fields, scopes, routes, columns, film} = JSON.parse($('data').textContent);
  const repo = edition.repository + '/blob/main/docs/';
  const byId = new Map(items.map(r => [r.id, r]));
  const intakeDates = [...new Set(items.map(r => r.added))].sort().reverse();
  const index = new Map();
  const pickOrder = new Map(edition.picks.map((id, i) => [id, i]));
  const PAGE = 30;
  const STORE = 'one-second:2026-12:stars';
  const bookmarks = new Set();
  try {
    for (const i of JSON.parse(localStorage.getItem(STORE) || '[]')) {
      if (byId.has(i)) bookmarks.add(i);
    }
  } catch {}
  const clean = s => s.normalize('NFKC').toLowerCase().replace(/[-–_ ·\s]/g,'');
  for (const r of items) {
    index.set(r.id, clean([r.name, r.task, r.route, fields[r.field].label, fields[r.field].description, r.topic_name,
      r.setup, r.method, r.caveat, r.baseline, r.date, r.after, r.prior, r.source.title, r.source.url, r.id === 'weng' ? 'Jiayi Weng WengJiayi Trinkle23897' : '',
      r.resource || '', r.note || '', r.source.type, r.timing, scopes[r.scope]].join('\u0000')));
  }
  const initial = {q:'',batch:'',field:'',route:'',scope:'',time:'',sort:'',base:false,resource:false,saved:false,picks:false,id:'',view:'',budget:'',area:''};
  let state = {...initial}, limit = PAGE, timer;
  const el = (tag, cls = '', content = '') => {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (content !== '') n.textContent = content;
    return n;
  };
  const link = (txt, href) => {
    const n = el('a', '', txt + ' ↗');
    n.href = href;
    n.target = '_blank';
    n.rel = 'noopener noreferrer';
    return n;
  };
  const option = (id,key,text) => $(id).add(new Option(text,key));
  function toast(message) {
    clearTimeout(timer);
    $('toast').textContent = message;
    $('toast').hidden = false;
    timer = setTimeout(() => $('toast').hidden = true, 2200);
  }
  function makeFilter(container, key, name, value, count) {
    const btn = el('button', '', name);
    btn.dataset.value = value;
    if (key === 'scope') {
      const short = {Task:'Task', Step:'Step', 'First output':'First', Amortized:'Batch'}[value];
      if (short) {
        btn.setAttribute('aria-label',name);
        btn.replaceChildren(el('span','wide',name), el('span','short',short));
      }
    }
    if (count) btn.append(el('span','field-num',count));
    btn.addEventListener('click', () => {
      change(key, value);
      if (key === 'field') $('catalog').scrollIntoView({block:'start'});
    });
    $(container).append(btn);
  }
  const motion=matchMedia('(prefers-reduced-motion: reduce)');
  function format(ms) {
    if (ms===0) return '0 ms';
    const scalar=ms>=1000?ms/1000:ms<1?ms*1000:ms;
    return +scalar.toPrecision(4)+(ms>=1000?' s':ms<1?' µs':' ms');
  }
  let saving;
  function saveURL() {
    clearTimeout(saving);
    const params = new URLSearchParams();
    for (const k of Object.keys(initial)) {
      if (state[k]) params.set(k, state[k] === true ? '1' : state[k]);
    }
    desk.save(params);
    player.save(params);
    const hash = params.toString();
    if (hash===location.hash.slice(1)) return;
    try {
      const url = new URL(location.href);
      url.hash = hash;
      history.replaceState(null, '', url.href);
    } catch {}
  }
  function loadURL() {
    const params = new URLSearchParams(location.hash.slice(1));
    state = {...initial};
    const batch = params.get('batch');
    if (batch === 'latest') state.batch = intakeDates[0];
    else if (intakeDates.includes(batch)) state.batch = batch;
    for (const k of ['field','route','sort','time']) {
      const v = params.get(k);
      if ([...$(k).options].some(o => o.value === v)) state[k] = v;
    }
    for (const k of ['base','resource','saved','picks']) state[k] = params.get(k) === '1';
    if (state.time==='dial') state.time='';
    if (params.get('view')==='map') state.view='map';
    const limitMs=Number(params.get('budget'));
    if (limitMs>=.01 && limitMs<10000) {state.budget=String(limitMs);state.time='';}
    if (chart.parse(params.get('area'))) {
      state.area=params.get('area');
      state.view='map';
    }
    state.q = params.get('q') || '';
    const scope = params.get('scope');
    if (Object.hasOwn(scopes, scope || '')) state.scope = scope;
    const id = params.get('id');
    if (byId.has(id)) state.id = id;
    limit = PAGE;
    desk.restore(params);
    player.restore(params);
    render(true);
    if ($('comparison').open || $('cinema').open) return;
    if (state.id) jumpToEntry();
    else if (Object.keys(initial).some(k => state[k])) $('catalog').scrollIntoView();
  }
  function jumpToEntry() {
    const n = $('p-' + state.id);
    if (n) n.scrollIntoView({block:'start'});
  }
  function change(k, value) {
    if (k==='time') state.budget='';
    if (k==='budget') {
      if (!state.time && state.budget===value) return;
      state.time='';
    }
    if (k==='view' && !value) state.area='';
    state[k] = value;
    state.id = '';
    limit = PAGE;
    render();
    if (k==='budget' && $('dial').classList.contains('turning')) {
      clearTimeout(saving);
      saving=setTimeout(saveURL,90);
    } else saveURL();
  }
  function openProject(id,keep=false) {
    if (!byId.has(id)) return;
    state={...(keep?state:initial),id};
    limit=PAGE;
    render();
    jumpToEntry();
    saveURL();
  }
  function reset(jump) {
    state = {...initial};
    limit = PAGE;
    render();
    saveURL();
    if (jump) $('catalog').scrollIntoView();
  }
  const press = (btn,v) => btn.setAttribute('aria-pressed',String(v));
  let activeBatch;
  function syncBatch() {
    if (activeBatch === state.batch) return;
    activeBatch = state.batch;
    $('batchbar').hidden = !activeBatch;
    $('batch').value = activeBatch;
    const rows = activeBatch ? items.filter(r=>r.added===activeBatch) : items;
    const counts = new Map();
    for (const r of rows) counts.set(r.field, (counts.get(r.field) || 0) + 1);
    $('field-count').textContent = counts.size;
    for (const btn of $('fields').children) {
      const key = btn.dataset.value;
      const n = key ? counts.get(key) || 0 : rows.length;
      btn.querySelector('.field-num').textContent = n;
      btn.hidden = !n;
    }
    for (const option of $('field').options) {
      option.disabled = !!option.value && !counts.has(option.value);
    }
    $('pickn').textContent = rows.filter(r=>pickOrder.has(r.id)).length;
  }
  function sync() {
    syncBatch();
    $('picks').disabled = !state.picks && $('pickn').textContent === '0';
    for (const key of ['field','route','sort','time']) {
      $(key).value = state[key];
      $(key).classList.toggle('has',!!state[key]);
    }
    for (const k of ['saved','picks']) press($(k),state[k]);
    for (const btn of $('fields').children) press(btn,btn.dataset.value === state.field);
    for (const btn of $('scopes').children) press(btn,btn.dataset.value === state.scope);
    for (const key of ['base','resource']) $(key).checked = state[key];
    if ($('search').value !== state.q) $('search').value = state.q;
    $('saven').textContent = bookmarks.size;
    $('clear').hidden = !Object.keys(initial).some(k => !['id','view'].includes(k) && !!state[k]);
    press($('as-list'),!state.view);
    press($('as-map'),state.view==='map');
    if (state.budget) {
      $('time').querySelector('[value=dial]').textContent='≤ '+format(+state.budget);
      $('time').value='dial';
      $('time').classList.add('has');
    }
  }
  function results(ignoreArea=false,ignoreLimit=false) {
    const area=ignoreArea?null:chart.parse(state.area);
    const keywords = state.q.trim().split(/\s+/).map(clean).filter(Boolean);
    return items.filter(r => {
      if (state.batch && r.added !== state.batch) return false;
      if (!chart.inBox(r,area)) return false;
      if (!ignoreLimit && state.budget && r.ms>Number(state.budget)) return false;
      if (state.field && r.field !== state.field) return false;
      if (state.scope && r.scope !== state.scope) return false;
      if (state.route && r.route !== state.route) return false;
      if (state.base && r.before_ms == null) return false;
      if (state.resource && !r.resource && r.source.type !== 'Repository') return false;
      if (state.saved && !bookmarks.has(r.id)) return false;
      if (state.picks && !pickOrder.has(r.id)) return false;
      if (!ignoreLimit && state.time === 'fast' && r.ms > 1000) return false;
      if (state.time === 'cross' && !(r.before_ms > 1000 && r.ms <= 1000 && r.baseline_timing !== 'Budget' && !['Budget','Estimate'].includes(r.timing))) return false;
      if (state.time === 'mid' && !(r.ms > 1000 && r.ms <= 3000)) return false;
      if (state.time === 'long' && r.ms <= 3000) return false;
      return keywords.every(word => index.get(r.id).includes(word));
    }).sort((a,b) => {
      if (state.sort === 'added') return b.added.localeCompare(a.added) || b.date.localeCompare(a.date);
      if (state.sort === 'recent') return b.date.localeCompare(a.date);
      if (state.sort === 'quick') return a.ms - b.ms;
      if (state.sort === 'slow') return (b.before_ms || 0) - (a.before_ms || 0);
      return (pickOrder.get(a.id) ?? 10000) - (pickOrder.get(b.id) ?? 10000);
    });
  }
  function decorateStar(btn, r) {
    const active = bookmarks.has(r.id);
    press(btn,active);
    btn.textContent = active ? '★' : '☆';
    btn.title = (active ? 'Unsave ' : 'Save ') + r.name;
    btn.setAttribute('aria-label',btn.title);
  }
  function star(btn, r) {
    const removed = bookmarks.delete(r.id);
    if (!removed) bookmarks.add(r.id);
    decorateStar(btn, r);
    $('saven').textContent = bookmarks.size;
    try {
      localStorage.setItem(STORE,JSON.stringify([...bookmarks]));
      toast(removed ? 'Removed from saved' : 'Saved in this browser');
    } catch {
      toast('Storage unavailable. Saved only for this page.');
    }
    if (state.saved && removed) {
      if (r.id === state.id) state.id = '';
      render();
      saveURL();
    }
  }
  function detail(r) {
    const box = el('div','detail');
    box.id = 'details-' + r.id;
    const line = el('div', 'meta');
    const date = 'Published ' + r.date + (r.updated ? ' · updated ' + r.updated : '') + ' · added ' + r.added;
    line.append(el('span','',date),el('span','',fields[r.field].label),el('span','',r.route),
      link(r.topic_name + (r.heat == null ? '' : ' · ' + r.heat.toLocaleString('en') + ' papers in snapshot'), repo + 'topics.md#t-' + r.topic));
    const dl = el('dl');
    for (const [name,text] of [['Baseline',r.baseline],['Setup',r.setup],['Method',r.method],['Trade-offs',r.caveat]]) {
      dl.append(el('dt','',name),el('dd','',text));
    }
    if (r.note) dl.append(el('dt','','Comparison'),el('dd','',r.note));
    const links = el('div','links');
    links.append(link(r.source.location,r.source.evidence),link(r.source.type,r.source.url));
    if (r.resource) links.append(link(r.resource_label,r.resource));
    if (['spansfm','weng'].includes(r.id)) {
      links.append(link('Reproduction',repo+'lab.md#'+(r.id === 'spansfm'?'span':'pen')));
    }
    const button = el('button','','Copy link');
    button.addEventListener('click', async () => {
      const base = edition.website || location.href.split('#')[0];
      const url = base + '#id=' + encodeURIComponent(r.id);
      try { await navigator.clipboard.writeText(url); toast('Link copied'); }
      catch { window.prompt('Project link', url); }
    });
    links.append(button);
    box.append(line,dl,el('p','pub',r.source.title),links);
    return box;
  }
  function setExpanded(row, r, value) {
    row.classList.toggle('open', value);
    row.querySelector('.expand').setAttribute('aria-expanded',String(value));
    row.querySelector('.fold').textContent = value ? '−' : '+';
    let panel = row.querySelector('.detail');
    if (value && !panel) {panel = detail(r); row.append(panel);}
    if (panel) panel.hidden = !value;
  }
  function closeActive() {
    if (!state.id) return;
    const current = $('p-' + state.id);
    if (current) setExpanded(current,byId.get(state.id),false);
    state.id = '';
  }
  function rowFor(r,i) {
    const row = el('article','entry');
    row.id = 'p-' + r.id;
    const main = el('div','entry-main');
    const toggle = el('button','expand');
    const headline = el('span','headline'), byline = el('span','byline');
    byline.append(el('span','proj',r.name),el('span', ['Stage','Amortized','First output'].includes(r.scope)?'tag warn':'tag',r.scope));
    headline.append(byline,el('span','blurb',r.task));
    const time = el('span','reading');
    if (r.before_ms != null) time.append(el('span','prior',r.prior),el('span','arrow','→'));
    time.append(el('span','val',r.after));
    const sign = el('span','fold','+');
    sign.setAttribute('aria-hidden','true');
    toggle.append(el('span','seq',String(i+1).padStart(2,'0')),headline,time,sign);
    const favorite = el('button','star');
    decorateStar(favorite,r);
    favorite.addEventListener('click',() => star(favorite,r));
    toggle.addEventListener('click',() => {
      const next = state.id !== r.id;
      closeActive();
      if (next) {state.id = r.id;setExpanded(row,r,true);}
      saveURL();
      if (row.getBoundingClientRect().top < 0) row.scrollIntoView({block:'start'});
    });
    const tools=el('div','entry-tools');
    tools.append(favorite,desk.addCompare(r));
    main.append(toggle,tools);
    row.append(main);
    setExpanded(row,r,state.id === r.id);
    return row;
  }
  function render(fromUrl=false) {
    const match = results();
    const idx = match.findIndex(r => r.id === state.id);
    if (idx < 0) state.id = '';
    else if (fromUrl || idx >= limit) limit = Math.max(limit, Math.ceil((idx+1)/PAGE)*PAGE);
    sync();
    $('total').closest('.resultbar').classList.toggle('with-field', !!state.field);
    $('total').textContent = match.length + (match.length === 1 ? ' project' : ' projects') + (state.field ? ' · ' + fields[state.field].label : '');
    const timed=state.budget || (state.time==='fast'?'1000':'');
    const edge={cross:1000,mid:3000}[state.time]||timed;
    dial.render(edge,match.length,timed?results(false,true).length:match.length,state.time);
    chart.display(state.view==='map',state.area?results(true):match,state.area,$('map').hidden);
    $('columns').hidden=!match.length;
    $('items').replaceChildren(...match.slice(0,limit).map(rowFor));
    $('empty').hidden = match.length > 0;
    $('export').hidden = !match.length;
    $('export').title = 'Export ' + match.length + ' results';
    $('empty-title').textContent = state.saved && !bookmarks.size ? 'No saved projects yet' : 'No matching projects';
    $('empty-note').textContent = state.saved && !bookmarks.size ? 'Select the star next to a project to save it here.' : 'Try another keyword or clear a filter.';
    const remaining = match.length - limit;
    $('more').hidden = remaining <= 0;
    if (remaining > 0) $('more').textContent = 'Load ' + Math.min(PAGE,remaining) + ' more ↓  ·  ' + remaining + ' remaining';
  }
  const desk=comparisonDesk({$, el, byId, scopes, edition, link, press, toast, saveURL, motion, format});
  const player=filmPlayer({$, byId, film, edition, openProject, saveURL});
  const dial=timeDial({$, items, change, press, format, motion});
  const chart=latencyMap({$, el, items, addCompare:desk.addCompare, openProject, change, motion});
  const night=()=>document.documentElement.dataset.theme==='night';
  function theme() {
    press($('theme'),night());
    document.querySelector('meta[name=theme-color]').content=night()?'#10131a':'#f5f3ec';
    dial.recolor();chart.recolor();
  }
  theme();
  $('theme').addEventListener('click',()=>{
    const key=night()?'day':'night';
    document.documentElement.dataset.theme=key;
    try {localStorage.setItem('one-second:theme',key);} catch {}
    theme();
  });
  $('show-map').addEventListener('click',()=>{
    change('view','map');$('catalog').scrollIntoView();
  });
  $('as-map').addEventListener('click',()=>change('view','map'));
  $('as-list').addEventListener('click',()=>change('view',''));
  $('dial').addEventListener('lostpointercapture',saveURL);
  option('field','','Category');
  makeFilter('fields','field','All categories','',items.length);
  for (const [k,f] of Object.entries(fields)) {
    option('field',k,f.label);
    makeFilter('fields','field',f.label,k,items.filter(r=>r.field===k).length);
  }
  makeFilter('scopes','scope','All','');
  for (const [key,name] of Object.entries(scopes)) makeFilter('scopes','scope',name,key);
  option('route','','All methods');
  for (const route of routes) option('route',route,route);
  const labelDate = new Intl.DateTimeFormat('en-GB', {day:'numeric', month:'short', year:'numeric', timeZone:'UTC'});
  for (const date of intakeDates) option('batch', date, labelDate.format(new Date(date)));
  $('batch').addEventListener('change', e=>change('batch',e.target.value));
  $('all-dates').addEventListener('click',()=>{
    change('batch','');
    $('search').focus({preventScroll:true});
  });
  $('search').addEventListener('input', e=>change('q',e.target.value));
  for (const k of ['field','route','time','sort']) $(k).addEventListener('change',e=>change(k,e.target.value));
  for (const k of ['saved','picks']) $(k).addEventListener('click',()=>change(k,!state[k]));
  for (const k of ['base','resource']) $(k).addEventListener('change',e=>change(k,e.target.checked));
  for (const k of ['restart','clear']) $(k).addEventListener('click',()=>reset(true));
  $('more').addEventListener('click',()=>{
    const firstNew = limit;
    limit += PAGE;
    render();
    $('items').children[firstNew]?.querySelector('.expand').focus({preventScroll:true});
  });
  if (location.protocol === 'file:') $('download').hidden = true;
  $('export').addEventListener('click', () => {
    const list = results();
    if (!list.length) return;
    const cell = value => {
      const s = String(value ?? '');
      return /[",\n\r]/.test(s) ? '"' + s.replaceAll('"','""') + '"' : s;
    };
    const keys = Object.entries(columns).map(([key,path]) => (path || key).split('.'));
    const lines = [Object.keys(columns).join(',')];
    for (const r of list) {
      lines.push(keys.map(path => cell(path.reduce((o,k) => o?.[k], r))).join(','));
    }
    const url = URL.createObjectURL(new Blob(['\ufeff',lines.join('\n'),'\n'], {type:'text/csv;charset=utf-8'}));
    const a = el('a');
    a.href = url;
    a.download = 'one-second-' + (state.field || 'catalog') + '-' + list.length + '.csv';
    document.body.append(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url),30000);
  });
  $('back').addEventListener('click',()=>window.scrollTo(0,0));
  $('home').addEventListener('click',e=>{e.preventDefault();desk.clear();reset(false);window.scrollTo(0,0);});
  document.querySelectorAll('[data-jump]').forEach(btn=>btn.addEventListener('click',()=>{
    openProject(btn.dataset.jump);
  }));
  document.querySelector('.skip').addEventListener('click', e => {
    e.preventDefault();
    $('catalog').scrollIntoView();
    $('search').focus({preventScroll:true});
  });
  window.addEventListener('hashchange',loadURL);
  document.addEventListener('keydown',e=>{
    if (document.querySelector('dialog[open]')) return;
    if (e.key === 'Escape' && state.id) {closeActive(); saveURL();}
    if (e.key === '/' && !e.altKey && !e.metaKey && !e.ctrlKey && !['SELECT','INPUT','TEXTAREA'].includes(e.target.tagName)) {
      e.preventDefault();
      $('search').focus();
      $('search').select();
    }
  });
  loadURL();
})();
