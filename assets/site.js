/* Ian Cecil Scott — shared scripts: menu, lab tools list, sound-field sphere, score folio + zoom, video */
{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const AR='<svg class="ar" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17L17 7M9 7h8v8"/></svg>';

/* menu */
const nav=$("#nav"),mb=$("#mbtn");
if(nav&&mb){mb.onclick=()=>{const o=nav.classList.toggle("open");mb.setAttribute("aria-expanded",String(o))};
 nav.addEventListener("click",e=>{if(e.target.closest("a")){nav.classList.remove("open");mb.setAttribute("aria-expanded","false")}})}

/* Theory Lab list (home) */
const tl=$("#tools");
if(tl){const T=[
 ["Pitch Class Set Matrix","Interactive matrix for moving between transpositions of a pitch-class set through their common tones.","lab.html#pcs-matrix"],
 ["Beat Frequency Calculator","Composing tool for calculating beating between close frequencies and harmonic interference.","lab.html#beat-frequency"],
 ["3D Orchestration — VR spatialisation","Virtual-reality spatialisation software, developed with Jamie Clarke, Seán Dunne and Brian Duggan.","lab.html#3d-orchestration"],
 ["Perfect Pitcher — ambient sound separator","Separating single sources from a recorded room.","lab.html#perfect-pitcher"],
 ["Il Fotosintetizzatore","A playful simulator of the gadgets that turn plants into music, made for the Scientificast podcast.","lab.html#fotosintetizzatore"]];
 tl.innerHTML=T.map(([t,d,u],i)=>`<li><div class="n"><span class="mono">${String(i+1).padStart(2,"0")}</span><div><h3>${esc(t)}</h3><p>${esc(d)}</p></div></div><a class="ib" href="${esc(u)}" aria-label="Open ${esc(t)}">${AR}</a></li>`).join("")}

/* sphere of points: a 3D sound field. Drag to turn it; the red source follows the pointer.
   "Sound on" places a soft beating tone at the source with HRTF panning (best with headphones). */
const cv=$("#sphere");
if(cv){const cx=cv.getContext("2d"),RM=matchMedia("(prefers-reduced-motion:reduce)").matches,box=cv.parentElement;
 const P=[];{const N=520,g=Math.PI*(3-Math.sqrt(5));for(let i=0;i<N;i++){const y=1-2*(i+.5)/N,r=Math.sqrt(1-y*y),a=i*g;P.push([Math.cos(a)*r,y,Math.sin(a)*r])}}
 let W=0,H=0,vis=true,yaw=0,pit=.35,drag=null,hov=null,t=0,last=performance.now();const S=[.7,0,0];
 const size=()=>{const r=cv.getBoundingClientRect(),d=Math.min(2,devicePixelRatio||1);W=r.width;H=r.height;cv.width=W*d;cv.height=H*d;cx.setTransform(d,0,0,d,0,0)};
 cv.style.touchAction="pan-y";cv.style.cursor="grab";
 const sb=document.createElement("button");sb.type="button";sb.className="snd";sb.setAttribute("aria-pressed","false");sb.textContent="Sound off";sb.title="Hear the source move in 3D (best with headphones)";box.appendChild(sb);
 const hint=document.createElement("span");hint.className="shint mono";hint.textContent="Drag to turn · move to place the sound";box.appendChild(hint);
 const geo=()=>{const R=Math.min(W,H)*.4;return{R,X:W/2,Y:H/2}};
 const loc=e=>{const b=cv.getBoundingClientRect(),{R,X,Y}=geo();return[(e.clientX-b.left-X)/R,(Y-(e.clientY-b.top))/R]};
 cv.addEventListener("pointerdown",e=>{drag={x:e.clientX,y:e.clientY,yaw,pit};cv.setPointerCapture(e.pointerId);cv.style.cursor="grabbing"});
 cv.addEventListener("pointermove",e=>{hov=loc(e);if(drag){yaw=drag.yaw+(e.clientX-drag.x)/Math.max(W,1)*3.2;pit=Math.max(-1.2,Math.min(1.2,drag.pit+(e.clientY-drag.y)/Math.max(H,1)*2))}});
 const up=()=>{drag=null;cv.style.cursor="grab"};cv.addEventListener("pointerup",up);cv.addEventListener("pointercancel",up);
 cv.addEventListener("pointerleave",()=>{if(!drag)hov=null});
 /* audio */
 let ac=null,pan=null,lp=null,mg=null,on=false;
 const mk=()=>{ac=new (window.AudioContext||window.webkitAudioContext)();pan=new PannerNode(ac,{panningModel:"HRTF",distanceModel:"inverse",refDistance:1});
  lp=new BiquadFilterNode(ac,{type:"lowpass",frequency:1200,Q:.7});mg=new GainNode(ac,{gain:0});
  [[220,.5],[221.6,.5],[330,.18],[440.8,.08]].forEach(([f,g])=>{const o=new OscillatorNode(ac,{type:f>300?"triangle":"sine",frequency:f}),v=new GainNode(ac,{gain:g});o.connect(v).connect(lp);o.start()});
  lp.connect(pan).connect(mg).connect(ac.destination)};
 sb.addEventListener("click",()=>{if(!ac)mk();on=!on;if(on)ac.resume();sb.setAttribute("aria-pressed",String(on));sb.textContent=on?"Sound on":"Sound off"});
 const draw=()=>{cx.clearRect(0,0,W,H);const ink=getComputedStyle(document.body).color,AC=getComputedStyle(document.documentElement).getPropertyValue("--accent").trim()||"#C81E1E",{R,X,Y}=geo(),cy=Math.cos(yaw),sy=Math.sin(yaw),cp=Math.cos(pit),sp=Math.sin(pit);
  for(const p of P){const x=p[0]*cy-p[2]*sy,z=p[0]*sy+p[2]*cy,y=p[1]*cp-z*sp,z2=p[1]*sp+z*cp,k=3.2/(3.2+z2),d=(x-S[0])**2+(y-S[1])**2+(z2-S[2])**2;
   cx.globalAlpha=.15+.55*(1-(z2+1)/2);cx.fillStyle=d<.07?AC:ink;const s=d<.07?2.2:1.6;cx.fillRect(X+x*R*k-s/2,Y-y*R*k-s/2,s,s)}
  const k=3.2/(3.2+S[2]),sx=X+S[0]*R*k,sy2=Y-S[1]*R*k;cx.globalAlpha=1;cx.fillStyle=AC;cx.fillRect(sx-3.5,sy2-3.5,7,7);
  cx.strokeStyle=AC;cx.lineWidth=1;for(let i=0;i<3;i++){const ph=RM?(i+1)/4:((t*.7)+i/3)%1;cx.globalAlpha=(1-ph)*.55;cx.beginPath();cx.arc(sx,sy2,5+ph*30*k,0,Math.PI*2);cx.stroke()}cx.globalAlpha=1};
 new ResizeObserver(()=>{size();draw()}).observe(cv);
 new IntersectionObserver(([e])=>vis=e.isIntersecting).observe(cv);
 const tick=n=>{const dt=Math.min(.05,(n-last)/1000);last=n;t+=dt;
  if(!drag&&!RM)yaw+=dt*.18;
  let T;if(hov){let[nx,ny]=hov,d=Math.hypot(nx,ny);if(d>1){nx/=d;ny/=d;d=1}T=[nx,ny,-Math.sqrt(Math.max(0,1-d*d))]}
  else{const a=t*.5;T=[Math.cos(a)*.8,Math.sin(t*.31)*.35,Math.sin(a)*.8]}
  for(let i=0;i<3;i++)S[i]+=(T[i]-S[i])*Math.min(1,dt*7);
  if(vis)draw();
  if(ac){const now=ac.currentTime;mg.gain.setTargetAtTime(on&&vis?.16:0,now,.15);
   pan.positionX.setTargetAtTime(S[0]*2,now,.05);pan.positionY.setTargetAtTime(S[1]*2,now,.05);pan.positionZ.setTargetAtTime(S[2]*2,now,.05);
   lp.frequency.setTargetAtTime(700+(S[1]+1)*650,now,.1)}
  requestAnimationFrame(tick)};
 size();requestAnimationFrame(tick)}

/* score folio: tabs, captions, enlarge */
const fo=$(".folio");
if(fo){const pages=JSON.parse(fo.dataset.pages),img=$(".fview img",fo),fl=$(".fl",fo),fc=$(".fc",fo),tabs=$$(".ftabs button",fo),title=(document.querySelector("h1")||{}).textContent||"";
 let cur=0;
 const show=i=>{cur=(i+pages.length)%pages.length;const p=pages[cur];img.src=p.src;img.alt=title+" "+p.label;fl.textContent=`Folio ${String(cur+1).padStart(2,"0")} / ${String(pages.length).padStart(2,"0")} — ${p.label}`;fc.textContent=p.cap;tabs.forEach((b,k)=>b.setAttribute("aria-pressed",String(k===cur)));if(zm.classList.contains("on"))zshow()};
 tabs.forEach((b,k)=>b.onclick=()=>show(k));
 const zm=$("#zoom"),zi=$("img",zm),zl=$(".zl",zm);let back=null;
 const zshow=()=>{const p=pages[cur];zi.src=p.src;zi.alt=title+" "+p.label;zl.textContent=`${title} — ${p.label} (${cur+1}/${pages.length})`};
 const zopen=()=>{back=document.activeElement;zshow();zm.classList.add("on");document.documentElement.style.overflow="hidden";$("[data-z=close]",zm).focus()};
 const zclose=()=>{zm.classList.remove("on","full");document.documentElement.style.overflow="";back&&back.focus()};
 $(".fview",fo).onclick=zopen;
 zm.addEventListener("click",e=>{const b=e.target.closest("[data-z]");if(b){const a=b.dataset.z;if(a==="close")zclose();if(a==="prev")show(cur-1);if(a==="next")show(cur+1);if(a==="size"){zm.classList.toggle("full");b.textContent=zm.classList.contains("full")?"Fit to screen":"Actual size"}}
  else if(e.target===zi){zm.classList.toggle("full");$("[data-z=size]",zm).textContent=zm.classList.contains("full")?"Fit to screen":"Actual size"}});
 document.addEventListener("keydown",e=>{if(!zm.classList.contains("on"))return;if(e.key==="Escape")zclose();if(e.key==="ArrowRight")show(cur+1);if(e.key==="ArrowLeft")show(cur-1)})}

/* video: loads only when asked */
$$(".vid[data-video]").forEach(v=>{const b=$(".pl",v);if(!b)return;b.onclick=()=>{const f=document.createElement("iframe");f.src=v.dataset.video;f.allow="autoplay; fullscreen";f.allowFullscreen=true;f.title="Performance video";v.appendChild(f);b.remove();const s=$(".bar .mono",v);if(s)s.textContent="Playing"}});

/* Music: the full list of works opens under the first three */
$$(".wlbtn").forEach(b=>{const x=document.getElementById(b.getAttribute("aria-controls"));if(!x)return;document.documentElement.classList.add("js");const t=$(".t",b),n=$(".mono",b),t0=t.textContent,n0=n.textContent;
 b.addEventListener("click",()=>{const o=b.getAttribute("aria-expanded")!=="true";b.setAttribute("aria-expanded",String(o));x.classList.toggle("open",o);t.textContent=o?"Show fewer works":t0;n.textContent=o?"":n0;if(!o)b.closest(".rep").scrollIntoView({block:"start",behavior:matchMedia("(prefers-reduced-motion:reduce)").matches?"auto":"smooth"})})});

/* podcast player: plays an episode from the start of the ScientificHi-Fi segment, one at a time */
{const fmt=s=>{s=Math.max(0,Math.floor(s||0));const h=Math.floor(s/3600),m=Math.floor(s%3600/60),x=String(s%60).padStart(2,"0");return h?h+":"+String(m).padStart(2,"0")+":"+x:m+":"+x};
 let cur=null;
 $$(".ply").forEach(p=>{const src=p.dataset.src,st=+p.dataset.start||0,du=+p.dataset.dur||0,b=$(".pp",p),tr=$(".trk",p),fl=$(".fill",p),tm=$(".tm",p);let a=null;
  const mk=$(".mk",p);if(mk&&du&&st)mk.style.left=(st/du*100)+"%";
  const upd=()=>{if(!a)return;const d=a.duration||du;fl.style.width=(a.currentTime/d*100)+"%";tm.textContent=fmt(a.currentTime)+" / "+fmt(d);tr.setAttribute("aria-valuenow",Math.floor(a.currentTime));tr.setAttribute("aria-valuetext",fmt(a.currentTime))};
  const set=on=>{p.classList.toggle("on",on);b.setAttribute("aria-pressed",String(on));b.setAttribute("aria-label",on?"Pause":"Play")};
  const get=()=>{if(a)return a;a=new Audio();a.preload="none";a.src=src+(st?"#t="+st:"");
   a.addEventListener("timeupdate",upd);a.addEventListener("play",()=>{if(cur&&cur!==a)cur.pause();cur=a;set(true)});
   a.addEventListener("pause",()=>set(false));a.addEventListener("ended",()=>set(false));
   a.addEventListener("loadedmetadata",()=>{if(st&&a.currentTime<st-1)a.currentTime=st;upd()});return a};
  b.addEventListener("click",()=>{const x=get();x.paused?x.play():x.pause()});
  const seek=t=>{const x=get(),go=()=>{x.currentTime=Math.max(0,Math.min(t,(x.duration||du)-1));upd()};if(x.readyState>=1)go();else{x.addEventListener("loadedmetadata",go,{once:true});x.play()}};
  tr.addEventListener("click",e=>{const r=tr.getBoundingClientRect();seek((e.clientX-r.left)/r.width*((a&&a.duration)||du))});
  tr.addEventListener("keydown",e=>{const t=a?a.currentTime:st;if(e.key==="ArrowRight"){seek(t+10);e.preventDefault()}else if(e.key==="ArrowLeft"){seek(t-10);e.preventDefault()}else if(e.key===" "||e.key==="Enter"){b.click();e.preventDefault()}});
 })}

/* motion: image zoom, row fill, labelled cursor, scroll reveal (all off with reduced motion) */
(()=>{const RM=matchMedia("(prefers-reduced-motion:reduce)").matches,FINE=matchMedia("(hover:hover) and (pointer:fine)").matches;
 const add=(sel,cls)=>$$(sel).forEach(e=>e.classList.add(cls));
 [".wl a",".tools li",".lidx a",".pm .r ol a",".cards .card"].forEach(s=>$$(s).forEach((e,i)=>{e.classList.add("fx-row");if(i%2)e.classList.add("fx-red")}));
 add(".plate, .card .im, .hero, .fig button, .sel .tile, .wall a, .ixg .im","fx-zoom");
 if(RM)return;
 document.documentElement.classList.add("mo");
 /* reveal: each image opens once, like a curtain, when it reaches the screen */
 const rv=$$(".sel .tile, .plate, .hero, .bench .screen, .zcov");
 if("IntersectionObserver" in window&&rv.length){const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add("in");io.unobserve(e.target)}}),{rootMargin:"0px 0px -8% 0px"});
  /* anything already on screen opens at once; the rest opens as it arrives.
     (the closed curtain keeps a 1px line, because some browsers treat a fully clipped element as invisible) */
  rv.forEach(e=>{const r=e.getBoundingClientRect();e.classList.add("rv");if(r.top<innerHeight*.92&&r.bottom>0)requestAnimationFrame(()=>requestAnimationFrame(()=>e.classList.add("in")));else io.observe(e)})}
 /* labelled cursor over media */
 if(!FINE)return;
 const L=[[".fig button","View"],[".sel a","Play"],[".fview","Enlarge"],[".zcov","Read"],[".vid","Play"],[".ixg a","Go to"]];
 L.forEach(([s,t])=>$$(s).forEach(e=>e.dataset.cur=t));
 if(!$("[data-cur]"))return;
 const c=document.createElement("div");c.className="cur";c.setAttribute("aria-hidden","true");document.body.appendChild(c);
 document.documentElement.classList.add("has-cur");
 let x=0,y=0,cx=0,cy=0,run=false;
 const loop=()=>{cx+=(x-cx)*.25;cy+=(y-cy)*.25;c.style.transform=`translate(${cx}px,${cy}px)`;if(Math.abs(x-cx)+Math.abs(y-cy)>.3)requestAnimationFrame(loop);else run=false};
 addEventListener("pointermove",e=>{x=e.clientX;y=e.clientY;const t=e.target.closest&&e.target.closest("[data-cur]");
  if(t){if(c.textContent!==t.dataset.cur)c.textContent=t.dataset.cur;if(!c.classList.contains("on")){cx=x;cy=y;c.classList.add("on")}}else c.classList.remove("on");
  if(!run){run=true;requestAnimationFrame(loop)}},{passive:true});
 document.addEventListener("pointerleave",()=>c.classList.remove("on"));
})();
}
