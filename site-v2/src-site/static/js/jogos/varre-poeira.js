(function(){
  const canvas=document.getElementById("c");
  const ctx=canvas.getContext("2d");
  const hud=document.getElementById("hud");
  const msg=document.getElementById("msg");
  const PORT=innerWidth<640;                              // phones: a tall floor that fills the screen
  const W=PORT?600:900, H=PORT?760:520;
  canvas.width=W; canvas.height=H;
  const R=PORT?52:44;                                     // broom reach: wide enough to herd with a finger
  let broom={x:W*0.3,y:H*0.55,px:W*0.3,py:H*0.55};
  let pan=PORT?{x:W-130,y:H-150,w:110,h:90}:{x:760,y:300,w:110,h:90};
  let touch=false;
  let parts=[], collected=0, total=0, t0=0, running=false, level=1, raf=0;
  const levels=[
    {n:14, r:[4,7], name:"Cozinha: as migalhas"},
    {n:18, r:[4,8], name:"Sala: a poeira fina"},
    {n:12, r:[8,14], name:"Quintal: as folhas"}
  ];
  function spawn(){
    const L=levels[level-1];
    parts=[]; collected=0; total=L.n;
    for(let i=0;i<L.n;i++){
      parts.push({x:40+Math.random()*(pan.x-120), y:70+Math.random()*(H-140), vx:0, vy:0,
        r:L.r[0]+Math.random()*(L.r[1]-L.r[0]), ok:false, leaf:level===3});
    }
  }
  function setHud(){
    const s = running && t0 ? ((performance.now()-t0)/1000).toFixed(1) : "0.0";
    hud.innerHTML = `<span>Nível ${level}: <b>${levels[level-1].name}</b></span>
      <span>Na pá: <b>${collected}/${total}</b></span>
      <span>Tempo: <b>${s}s</b></span>`;
  }
  function pointer(e){
    const r=canvas.getBoundingClientRect();
    const x=(e.clientX-r.left)*W/r.width, y=(e.clientY-r.top)*H/r.height - (touch?R*1.1:0);   // on touch the broom sits above the finger, so it stays visible
    broom.px=broom.x; broom.py=broom.y; broom.x=x; broom.y=y;
  }
  canvas.addEventListener("pointerdown", e=>{ touch=e.pointerType==="touch"; canvas.setPointerCapture(e.pointerId); pointer(e); broom.px=broom.x; broom.py=broom.y; });
  canvas.addEventListener("pointermove", e=>{ if(!running) return; pointer(e); });
  window.addEventListener("keydown", e=>{
    if(!running || !e.key.startsWith("Arrow")) return;
    e.preventDefault();
    const step=28;
    if(e.key==="ArrowLeft"){broom.px=broom.x; broom.x=Math.max(20,broom.x-step);}
    if(e.key==="ArrowRight"){broom.px=broom.x; broom.x=Math.min(W-20,broom.x+step);}
    if(e.key==="ArrowUp"){broom.py=broom.y; broom.y=Math.max(20,broom.y-step);}
    if(e.key==="ArrowDown"){broom.py=broom.y; broom.y=Math.min(H-20,broom.y+step);}
  });
  function tick(){
    if(!running) return;
    const dx=broom.x-broom.px, dy=broom.y-broom.py;
    const speed=Math.hypot(dx,dy);
    parts.forEach(p=>{
      if(p.ok) return;
      const d=Math.hypot(p.x-broom.x, p.y-broom.y);
      const mx=pan.x+pan.w*0.4, my=pan.y+pan.h/2, dm=Math.hypot(mx-p.x, my-p.y)||1;
      if(d < R+p.r && speed>0.4){
        // the stroke moves the crumb, and part of it always goes toward the pan: a sweep in roughly the right
        // direction is enough, and a crumb in a corner comes out with any stroke
        p.vx += dx*0.35 + (mx-p.x)/dm*Math.min(speed,25)*0.2; p.vy += dy*0.35 + (my-p.y)/dm*Math.min(speed,25)*0.2;
      }
      // the pan's lip: anything that gets close is pulled in, so the last crumb is not a chase
      if(dm<190){ const k=dm<80?0.7:0.45; p.vx += (mx-p.x)/dm*k; p.vy += (my-p.y)/dm*k; }
      p.vx *= 0.86; p.vy *= 0.86;
      p.x += p.vx; p.y += p.vy;
      // walls bounce, and a broom pinning a crumb against a wall slides it out along the wall toward the pan
      if(p.x<p.r){ p.x=p.r; p.vx=Math.abs(p.vx)*0.6+0.8; }
      if(p.x>pan.x+pan.w-p.r){ p.x=pan.x+pan.w-p.r; p.vx=-Math.abs(p.vx)*0.6; p.vy += (my>p.y?1:-1)*0.8; }
      if(p.y<40+p.r){ p.y=40+p.r; p.vy=Math.abs(p.vy)*0.6+0.8; }
      // resting against the pan-side wall or the floor edge: slide along it into the pan
      if(p.x>=pan.x+pan.w-p.r-1 && Math.abs(p.y-my)>pan.h*0.3) p.vy += (my>p.y?1:-1)*0.35;
      if(p.y>=H-p.r-1 && p.x<pan.x) p.vx += 0.3;
      if(p.y>H-p.r){ p.y=H-p.r; p.vy=-Math.abs(p.vy)*0.6-0.8; }
      if(p.x>pan.x-6 && p.x<pan.x+pan.w && p.y>pan.y && p.y<pan.y+pan.h){
        p.ok=true; collected++;
      }
    });
    broom.px=broom.x; broom.py=broom.y;
    draw(); setHud();
    if(collected>=total){ finish(); return; }
    raf=requestAnimationFrame(tick);
  }
  function draw(){
    ctx.clearRect(0,0,W,H);
    ctx.fillStyle="#efe8d8"; ctx.fillRect(0,0,W,H);
    ctx.strokeStyle="#d5d5cf"; ctx.lineWidth=1;
    for(let x=0;x<W;x+=60){ctx.beginPath();ctx.moveTo(x,0);ctx.lineTo(x,H);ctx.stroke();}
    for(let y=0;y<H;y+=60){ctx.beginPath();ctx.moveTo(0,y);ctx.lineTo(W,y);ctx.stroke();}
    // dustpan
    ctx.fillStyle="#4b4b47"; ctx.fillRect(pan.x, pan.y, pan.w, pan.h);
    ctx.fillStyle="#12813a"; ctx.fillRect(pan.x-6, pan.y, 8, pan.h);
    ctx.fillStyle="#121212"; ctx.fillRect(pan.x+pan.w-8, pan.y+pan.h/2-8, 36, 10);
    ctx.fillStyle="#121212"; ctx.font="700 20px Atkinson Hyperlegible, sans-serif"; ctx.textAlign="center"; ctx.fillText("pá", pan.x+pan.w/2, pan.y-10);
    // dust
    parts.forEach(p=>{
      if(p.ok) return;
      ctx.beginPath();
      if(p.leaf){ ctx.fillStyle="#12813a"; ctx.ellipse(p.x,p.y,p.r,p.r*0.45, p.x, 0, Math.PI*2); }
      else { ctx.fillStyle="#3a2616"; ctx.arc(p.x,p.y,p.r,0,Math.PI*2); }
      ctx.fill();
    });
    // broom
    ctx.strokeStyle="#3a2616"; ctx.lineWidth=6; ctx.lineCap="round";
    ctx.fillStyle="rgba(18,18,18,.07)"; ctx.beginPath(); ctx.arc(broom.x, broom.y, R, 0, Math.PI*2); ctx.fill();   // reach
    ctx.beginPath(); ctx.moveTo(broom.x, broom.y-90); ctx.lineTo(broom.x, broom.y); ctx.stroke();
    ctx.fillStyle="#f2c12e"; ctx.beginPath(); ctx.ellipse(broom.x, broom.y+6, R*0.82, 15, 0, 0, Math.PI*2); ctx.fill();
    ctx.strokeStyle="#121212"; ctx.lineWidth=2; ctx.stroke();
    ctx.fillStyle="#3a2616";
    for(let i=-6;i<=6;i++){ ctx.fillRect(broom.x+i*R*0.12-1, broom.y+8, 2, 16); }
  }
  function finish(){
    running=false; cancelAnimationFrame(raf);
    const sec=((performance.now()-t0)/1000).toFixed(1);
    const key="vas-varre-"+level;
    let rec=sec;
    try { const best=localStorage.getItem(key); if(!best || +sec<+best) localStorage.setItem(key, sec); rec=localStorage.getItem(key)||sec; } catch(_) {}
    msg.hidden=false;
    const more=level<levels.length;
    msg.innerHTML=`<p class="h2" style="font-size:1.4rem">A pá ganhou.</p>
      <p>Você juntou tudo em <b>${sec}s</b>. Melhor neste nível: <b>${rec}s</b>.</p>
      <p>${more?"O próximo cômodo espera.":"Você varreu a casa inteira. A ordem, no guia de verdade, é de cima para baixo e do fundo para a porta — aqui a pressa era só o jogo."}</p>
      <p>${more?`<button class="btn" id="next">Próximo nível</button>`:""}
         <button class="btn btn--ghost" id="retry">Jogar de novo</button></p>`;
    const n=document.getElementById("next"); if(n) n.onclick=()=>{level++; start();};
    document.getElementById("retry").onclick=()=>start();
  }
  function start(){
    msg.hidden=true; spawn(); running=true; t0=performance.now();
    broom={x:200,y:300,px:200,py:300}; draw(); setHud();
    cancelAnimationFrame(raf); raf=requestAnimationFrame(tick);
  }
  document.getElementById("start").onclick=()=>{level=1; start();};
  spawn(); draw(); setHud();
})();
