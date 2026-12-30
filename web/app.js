'use strict';
(() => {
  const $ = id => document.getElementById(id);
  const {edition, items, fields, scopes, routes, columns} = JSON.parse($('data').textContent);
  const repo = edition.repository + '/blob/main/docs/';
  const byId = new Map(items.map(r => [r.id, r]));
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
    index.set(r.id, clean([r.name, r.task, r.route, fields[r.field].label, fields[r.field].en, r.topic_name,
      r.setup, r.method, r.caveat, r.baseline, r.date, r.after, r.prior, r.source.title, r.source.url, r.id === 'weng' ? 'Jiayi Weng WengJiayi Trinkle23897' : '',
      r.resource || '', r.note || '', r.source.type, r.timing, scopes[r.scope]].join('\u0000')));
  }
  const initial = {q:'',field:'',route:'',scope:'',time:'',sort:'',base:false,resource:false,saved:false,picks:false,id:''};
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
    if (count) btn.append(el('span','field-num',count));
    btn.addEventListener('click', () => {
      change(key, value);
      if (key === 'field') $('catalog').scrollIntoView({block:'start'});
    });
    $(container).append(btn);
  }
  function saveURL() {
    const params = new URLSearchParams();
    for (const k of Object.keys(initial)) {
      if (state[k]) params.set(k, state[k] === true ? '1' : state[k]);
    }
    const hash = params.toString();
    try {
      const url = new URL(location.href);
      url.hash = hash;
      history.replaceState(null, '', url.href);
    } catch {}
  }
  function loadURL() {
    const params = new URLSearchParams(location.hash.slice(1));
    state = {...initial};
    for (const k of ['field','route','sort','time']) {
      const v = params.get(k);
      if ([...$(k).options].some(o => o.value === v)) state[k] = v;
    }
    for (const k of ['base','resource','saved','picks']) state[k] = params.get(k) === '1';
    state.q = params.get('q') || '';
    if (Object.hasOwn(scopes, params.get('scope') || '')) state.scope = params.get('scope');
    const id = params.get('id');
    if (byId.has(id)) state.id = id;
    limit = PAGE;
    render(true);
    if (state.id) jumpToEntry();
    else if (Object.keys(initial).some(k => state[k])) $('catalog').scrollIntoView();
  }
  function jumpToEntry() {
    const n = $('p-' + state.id);
    if (n) n.scrollIntoView({block:'start'});
  }
  function change(k, value) {
    state[k] = value;
    state.id = '';
    limit = PAGE;
    render();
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
  function sync() {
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
    $('clear').hidden = !Object.keys(initial).some(k => k !== 'id' && !!state[k]);
  }
  function results() {
    const keywords = state.q.trim().split(/\s+/).map(clean).filter(Boolean);
    return items.filter(r => {
      if (state.field && r.field !== state.field) return false;
      if (state.scope && r.scope !== state.scope) return false;
      if (state.route && r.route !== state.route) return false;
      if (state.base && r.before_ms == null) return false;
      if (state.resource && !r.resource && r.source.type !== '代码库') return false;
      if (state.saved && !bookmarks.has(r.id)) return false;
      if (state.picks && !pickOrder.has(r.id)) return false;
      if (state.time === 'fast' && r.ms > 1000) return false;
      if (state.time === 'cross' && !(r.before_ms > 1000 && r.ms <= 1000)) return false;
      if (state.time === 'mid' && !(r.ms > 1000 && r.ms <= 3000)) return false;
      if (state.time === 'long' && r.ms <= 3000) return false;
      return keywords.every(word => index.get(r.id).includes(word));
    }).sort((a,b) => {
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
    btn.title = (active ? '取消收藏 ' : '收藏 ') + r.name;
    btn.setAttribute('aria-label',btn.title);
  }
  function star(btn, r) {
    const removed = bookmarks.delete(r.id);
    if (!removed) bookmarks.add(r.id);
    decorateStar(btn, r);
    $('saven').textContent = bookmarks.size;
    try {
      localStorage.setItem(STORE,JSON.stringify([...bookmarks]));
      toast(removed ? '已取消收藏' : '已收藏到本机');
    } catch {
      toast('浏览器限制本地存储，收藏只在此页有效');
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
    const date = r.date + (r.updated ? ' · ' + r.updated.slice(5) + ' 增补' : '');
    line.append(el('span','',date),el('span','',fields[r.field].label),el('span','',r.route),
      link(r.topic_name + ' · 当月 ' + r.heat.toLocaleString('en') + ' 篇', repo + 'topics.md#t-' + r.topic));
    const dl = el('dl');
    for (const [name,text] of [['对照',r.baseline],['条件',r.setup],['做法',r.method],['边界',r.caveat]]) {
      dl.append(el('dt','',name),el('dd','',text));
    }
    if (r.note) dl.append(el('dt','','注意'),el('dd','',r.note));
    const links = el('div','links');
    links.append(link(r.source.location,r.source.evidence),link(r.source.type,r.source.url));
    if (r.resource) links.append(link('项目入口',r.resource));
    if (['spansfm','weng'].includes(r.id)) {
      links.append(link('复算记录',repo+'lab.md#'+(r.id === 'spansfm'?'span':'pen')));
    }
    const button = el('button','','复制条目链接');
    button.addEventListener('click', async () => {
      const base = edition.website || location.href.split('#')[0];
      const url = base + '#id=' + encodeURIComponent(r.id);
      try { await navigator.clipboard.writeText(url); toast('已复制条目链接'); }
      catch { window.prompt('条目链接', url); }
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
    byline.append(el('span','proj',r.name),el('span', ['阶段','摊销','首响'].includes(r.scope)?'tag warn':'tag',r.scope));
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
    main.append(toggle,favorite);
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
    $('total').textContent = match.length + ' 项工作' + (state.field ? ' · ' + fields[state.field].label : '');
    $('items').replaceChildren(...match.slice(0,limit).map(rowFor));
    $('empty').hidden = match.length > 0;
    $('export').hidden = !match.length;
    $('export').title = '导出全部 ' + match.length + ' 项结果';
    $('empty-title').textContent = state.saved && !bookmarks.size ? '收藏夹还是空的' : '没有符合条件的项目';
    $('empty-note').textContent = state.saved && !bookmarks.size ? '点击项目旁的星号，就能在这里找到它。' : '换一个关键词，或减少筛选条件。';
    const remaining = match.length - limit;
    $('more').hidden = remaining <= 0;
    if (remaining > 0) $('more').textContent = '再看 ' + Math.min(PAGE,remaining) + ' 项　↓　还有 ' + remaining + ' 项';
  }
  option('field','','全部领域');
  makeFilter('fields','field','全部领域','',items.length);
  for (const [k,f] of Object.entries(fields)) {
    option('field',k,f.label);
    makeFilter('fields','field',f.label,k,items.filter(r=>r.field===k).length);
  }
  makeFilter('scopes','scope','全部','');
  for (const [key,name] of Object.entries(scopes)) makeFilter('scopes','scope',name,key);
  option('route','','全部方法');
  for (const route of routes) option('route',route,route);
  $('pickn').textContent = edition.picks.length;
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
  $('home').addEventListener('click',e=>{e.preventDefault();reset(false);window.scrollTo(0,0);});
  document.querySelectorAll('[data-jump]').forEach(btn=>btn.addEventListener('click',()=>{
    state = {...initial,id:btn.dataset.jump};
    limit = PAGE;
    render();
    jumpToEntry();
    saveURL();
  }));
  document.querySelector('.skip').addEventListener('click', e => {
    e.preventDefault();
    $('catalog').scrollIntoView();
    $('search').focus({preventScroll:true});
  });
  window.addEventListener('hashchange',loadURL);
  document.addEventListener('keydown',e=>{
    if (e.key === 'Escape' && state.id) {closeActive(); saveURL();}
    if (e.key === '/' && !e.altKey && !e.metaKey && !e.ctrlKey && !['SELECT','INPUT','TEXTAREA'].includes(e.target.tagName)) {
      e.preventDefault();
      $('search').focus();
      $('search').select();
    }
  });
  loadURL();
})();
