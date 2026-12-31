'use strict';

function filmPlayer({$, byId, film, edition, openProject, saveURL}) {
  const dialog=$('cinema'), video=$('movie'), select=$('chapter');
  const online=location.protocol!=='file:';
  const assets=(online?'./':edition.website)+'assets/';
  const asset=name=>assets+name+'?v='+film.versions[name];
  // Play the lead-in from the menu. Shared links pause just after the result lands.
  const chapters=film.chapters.map(({start,at,id})=>({
    start,still:at+.024,id,project:id,label:byId.get(id).field_name
  }));
  const choices=[
    {start:0,still:0,label:'Opening',project:chapters[0].id},
    ...chapters,
    {start:film.outro,still:film.outro+.95,id:'overview',label:'All '+chapters.length+' fields'},
    {start:film.reflection,still:film.reflection+.95,id:'reflection',label:'Time to try again',project:chapters[0].id},
    {start:film.question,still:film.duration-3.75,id:'question',label:'Closing question'}
  ];
  const projectAt=i=>byId.get(choices[i].project);
  $('film-table').href=(online?'./':edition.website)+'data/film-comparisons.csv';
  $('film-table').textContent=film.sample.paired+' comparisons · CSV ↓';
  let current=-1, mark='', videoFrame=0, copied;
  const segments=choices.map((chapter,i)=>{
    const start=Math.floor(chapter.start);
    const time=Math.floor(start/60)+':'+String(start%60).padStart(2,'0');
    select.add(new Option(time+'  '+chapter.label,String(i)));
    const button=document.createElement('button');
    button.title=time+'  '+chapter.label;
    button.setAttribute('aria-label','Jump to '+button.title);
    button.style.flexGrow=String((choices[i+1]?.start || film.duration)-chapter.start);
    button.addEventListener('click',()=>seek(i,true));
    $('sequence').append(button);
    return button;
  });
  function update(i) {
    if (i===current) return;
    current=i;
    const row=projectAt(i);
    select.value=String(i);
    segments.forEach((b,k)=>{
      b.setAttribute('aria-current',k===i?'step':'false');
      b.classList.toggle('past',k<i);
    });
    $('see-record').hidden=!row;
    $('film-table').hidden=!!row;
    const source=$('film-source');
    if (row) {
      $('see-record').textContent=row.name+' ↗';
      source.textContent='Source ↗';
      source.href=row.source.evidence;
    } else {
      source.textContent='Data ↗';
      source.href=edition.repository+'/blob/main/docs/film.md#paired';
    }
  }
  function sync(time=video.currentTime) {
    let i=0;
    while (i<choices.length-1 && choices[i+1].start<=time+.008) i++;
    update(i);
  }
  function frames(_,metadata) {
    if (!dialog.open) return;
    if (!video.seeking) sync(metadata.mediaTime);
    videoFrame=video.requestVideoFrameCallback(frames);
  }
  function seek(i,play) {
    update(i);
    mark=choices[i].id||'';
    video.currentTime=play ? choices[i].start : choices[i].still;
    if (play) video.play().catch(()=>{});
    saveURL();
  }
  function show(start,id) {
    if (!start) video.pause();
    const tall=matchMedia('(orientation: portrait) and (max-width: 900px)').matches;
    const suffix=tall?'-vertical':'';
    dialog.classList.toggle('portrait',tall);
    const src=asset('one-second'+suffix+'.mp4');
    if (video.getAttribute('src')!==src) {
      video.poster=asset('film-cover'+suffix+'.jpg');
      video.src=src;
      video.preload='metadata';
      $('film-download').href=src;
      $('film-note').hidden=true;
      if (online && !video.querySelector('track')) {
        const captions=document.createElement('track');
        captions.kind='captions';captions.label='English';captions.srclang='en';
        captions.src=asset('one-second.en.vtt');
        video.append(captions);
        if (captions.track.mode==='disabled') captions.track.mode='hidden';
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
    const row=projectAt(current);
    if (row) {close();openProject(row.id);}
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
  video.textTracks.addEventListener('change',()=>{
    const visible=Array.from(video.textTracks).some(track=>track.mode==='showing');
    dialog.classList.toggle('captions',visible);
  });
  video.addEventListener('error',()=>{
    $('film-note').textContent='The film needs a connection. The catalog, chart and comparisons work offline.';
    $('film-note').hidden=false;
  });
  // currentTime can lead the displayed frame under load. Use only one clock during playback.
  if (!video.requestVideoFrameCallback) video.addEventListener('timeupdate',()=>sync());
  video.addEventListener('seeked',()=>{if (video.paused || !video.requestVideoFrameCallback) sync();});
  return {
    restore(params){if (params.has('film')) show(false,params.get('film'));else close();},
    save(params){if (dialog.open) params.set('film',mark||'1');}
  };
}
