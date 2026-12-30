'use strict';

function filmPlayer({$, byId, film, edition, openProject, saveURL}) {
  const dialog=$('cinema'), video=$('movie'), select=$('chapter');
  const online=location.protocol!=='file:';
  const assets=(online?'./':edition.website)+'assets/';
  const chapters=film.chapters.map(({at,id})=>({at,id,label:byId.get(id).field_name}));
  const choices=[{at:0,label:'Opening'},...chapters,{at:film.outro,label:'The index'}];
  let current=-1, mark='', videoFrame=0, copied;
  const segments=choices.map((chapter,i)=>{
    const start=Math.floor(chapter.at);
    const time=Math.floor(start/60)+':'+String(start%60).padStart(2,'0');
    select.add(new Option(time+'  '+chapter.label,String(i)));
    const button=document.createElement('button');
    button.title=time+'  '+chapter.label;
    button.setAttribute('aria-label','Jump to '+button.title);
    button.style.flexGrow=String((choices[i+1]?.at || film.duration)-chapter.at);
    button.addEventListener('click',()=>seek(i,true));
    $('sequence').append(button);
    return button;
  });
  function update(i) {
    if (i===current) return;
    current=i;
    const row=byId.get(choices[i].id);
    select.value=String(i);
    segments.forEach((b,k)=>{
      b.setAttribute('aria-current',k===i?'step':'false');
      b.classList.toggle('past',k<i);
    });
    $('see-record').hidden=!row;
    $('film-source').hidden=!row;
    if (row) {
      $('see-record').textContent=row.name+' ↗';
      $('film-source').href=row.source.evidence;
    }
  }
  function sync(time=video.currentTime) {
    let i=0;
    while (i<choices.length-1 && choices[i+1].at<=time+.008) i++;
    update(i);
  }
  function frames(_,metadata) {
    if (!dialog.open) return;
    sync(metadata.mediaTime);
    videoFrame=video.requestVideoFrameCallback(frames);
  }
  function seek(i,play) {
    update(i);
    mark=choices[i].id||'';
    video.currentTime=choices[i].at+(i ? .024 : 0);
    if (play) video.play().catch(()=>{});
    saveURL();
  }
  function show(start,id) {
    const tall=matchMedia('(orientation: portrait) and (max-width: 900px)').matches;
    const suffix=tall?'-vertical':'';
    dialog.classList.toggle('portrait',tall);
    const src=assets+'one-second'+suffix+'.mp4';
    if (video.getAttribute('src')!==src) {
      video.poster=assets+'film-cover'+suffix+'.jpg';
      video.src=src;
      video.preload='metadata';
      $('film-download').href=src;
      $('film-note').hidden=true;
      if (online && !video.querySelector('track')) {
        const captions=document.createElement('track');
        captions.kind='captions';captions.label='English';captions.srclang='en';
        captions.src=assets+'one-second.en.vtt';
        video.append(captions);
      }
    }
    if (!dialog.open) dialog.showModal();
    const i=choices.findIndex(c=>c.id && c.id===id);
    if (i>0) seek(i,start);
    else {
      mark='';
      if (video.ended || !start) video.currentTime=0;
      sync();
      if (start) video.play().catch(()=>{});
      saveURL();
    }
    if (video.requestVideoFrameCallback) {
      if (videoFrame) video.cancelVideoFrameCallback(videoFrame);
      videoFrame=video.requestVideoFrameCallback(frames);
    }
  }
  function stop() {
    video.pause();
    if (videoFrame) {video.cancelVideoFrameCallback(videoFrame);videoFrame=0;}
  }
  function close() {
    stop();
    if (dialog.open) dialog.close();
  }
  $('watch').addEventListener('click',()=>show(true));
  dialog.querySelector('.close').addEventListener('click',close);
  dialog.addEventListener('click',e=>{if(e.target===dialog) close();});
  dialog.addEventListener('close',()=>{stop();saveURL();});
  $('see-record').addEventListener('click',()=>{
    const id=choices[current]?.id;
    if (id) {close();openProject(id);}
  });
  $('copy-scene').addEventListener('click',async()=>{
    const url=edition.website+'#film='+(choices[current]?.id || '1');
    try {
      await navigator.clipboard.writeText(url);
      $('copy-scene').textContent='Copied';
      clearTimeout(copied);
      copied=setTimeout(()=>$('copy-scene').textContent='Copy link',1800);
    } catch { window.prompt('Film link',url); }
  });
  select.addEventListener('change',()=>seek(+select.value,true));
  video.addEventListener('error',()=>{
    $('film-note').textContent='The film needs a connection. The catalog, chart and comparisons work offline.';
    $('film-note').hidden=false;
  });
  video.addEventListener('timeupdate',()=>sync());
  video.addEventListener('seeked',()=>sync());
  return {
    restore(params){if (params.has('film')) show(false,params.get('film'));else close();},
    save(params){if (dialog.open) params.set('film',mark||'1');}
  };
}
