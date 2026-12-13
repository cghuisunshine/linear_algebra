(()=>{
  const {lecture,stream,youtube}=document.currentScript.dataset;
  const seconds=stamp=>stamp.split(':').reduce((total,n)=>total*60+Number(n),0);
  let active;
  function close(){
    if(!active)return;
    const {video,panel,button}=active;
    active=null;
    video.pause();
    video.removeAttribute('src');
    video.load();
    panel.remove();
    button.setAttribute('aria-expanded','false');
    button.textContent='▶ Play section';
  }
  for(const meta of document.querySelectorAll('.chapter-meta')){
    const times=meta.querySelector('span').textContent;
    const [start,end]=times.split('–').map(seconds);
    const button=document.createElement('button');
    button.className='section-video';
    button.textContent='▶ Play section';
    button.setAttribute('aria-expanded','false');
    meta.append(button);
    button.onclick=()=>{
      const same=active?.button===button;
      close();
      if(same)return;
      const panel=document.createElement('div');
      panel.className='section-video';
      panel.innerHTML=`<video controls playsinline></video>
        <footer><span role="status"></span><button>Replay</button>
        <a target="_blank" rel="noopener noreferrer">YouTube ↗</a><button>Close</button></footer>`;
      const video=panel.querySelector('video');
      const status=panel.querySelector('[role=status]');
      const [replay,dismiss]=panel.querySelectorAll('button');
      panel.querySelector('a').href=`https://www.youtube.com/watch?v=${youtube}&t=${start}s`;
      video.setAttribute('aria-label',`Lecture ${lecture}, ${times}`);
      meta.closest('header').after(panel);
      active={button,video,panel};
      button.textContent='Close video';
      button.setAttribute('aria-expanded','true');
      dismiss.onclick=()=>{close();button.focus();};
      function play(){
        video.play().catch(error=>{
          if(error.name==='NotAllowedError')status.textContent='Press play to start.';
        });
      }
      function load(url){
        status.textContent='Loading '+times+'…';
        video.src=url+'#t='+start+','+end;
        play();
      }
      video.onerror=()=>{
        if(active?.video!==video)return;
        if(!video.src.startsWith(stream))load(stream);
        else status.textContent='Video unavailable. Try YouTube.';
      };
      video.onloadedmetadata=()=>{video.currentTime=start;};
      video.onplay=()=>{
        if(video.readyState && (video.currentTime>=end||video.currentTime<start))video.currentTime=start;
        status.textContent=times;
      };
      video.ontimeupdate=()=>{
        if(video.currentTime>=end||video.ended){
          video.pause();
          status.textContent='Section complete';
        }else if(video.readyState && video.currentTime<start && !video.seeking){
          video.currentTime=start;
        }
      };
      replay.onclick=()=>{video.currentTime=start;play();};
      load(location.protocol==='file:'?`sources/lecture-${lecture}.mp4`:stream);
      panel.scrollIntoView({block:'nearest'});
    };
  }
})();
