/* Neige des fêtes 2026-2027 (A2T .com et .fr) : s'arrête toute seule le 04/01/2027.
   Chargé après la page, ne bloque aucun clic, coupé si le visiteur a réduit les animations. */
(function(){
  var FIN=Date.parse('2027-01-04T00:00:00+01:00'),AN=Date.parse('2027-01-01T00:00:00+01:00'),now=Date.now();
  if(now>=FIN||window.__a2tNeige)return;window.__a2tNeige=1;
  var stop=0;try{stop=sessionStorage.getItem('a2t-neige')==='0';}catch(e){}
  if(stop)return;
  var calme=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  var c=null,raf=0,fl=[],W,H,D,g,av=0;
  function flocon(r){var s=document.createElement('canvas'),x,t=Math.ceil(r*4);s.width=s.height=t;x=s.getContext('2d');
    x.shadowColor='rgba(50,85,130,1)';x.shadowBlur=r*1.1;x.fillStyle='#fff';x.beginPath();x.arc(t/2,t/2,r,0,6.3);x.fill();return s;}
  function taille(){if(!c)return;D=Math.min(window.devicePixelRatio||1,2);W=innerWidth;H=innerHeight;c.width=W*D;c.height=H*D;g.setTransform(D,0,0,D,0,0);}
  /* 24/12 : quelques étoiles qui grossissent doucement, haut de l'accueil seulement, effacées devant textes et boutons */
  var accueil=document.body&&document.body.id==='index'||/^\/(index\.html)?$/.test(location.pathname),et=[],zones=[],zt=0;
  function dessin(){var s=document.createElement('canvas'),x,i,j;s.width=s.height=128;x=s.getContext('2d');
    x.translate(64,64);x.strokeStyle='#fff';x.lineCap='round';x.lineWidth=5;x.shadowColor='rgba(50,85,130,.9)';x.shadowBlur=7;x.beginPath();
    for(i=0;i<6;i++){x.moveTo(0,0);x.lineTo(0,-52);for(j=0;j<2;j++){var y=-24-j*15,l=15-j*4;x.moveTo(-l,y-l*.8);x.lineTo(0,y);x.lineTo(l,y-l*.8);}x.rotate(Math.PI/3);}
    x.stroke();return s;}
  function reperer(){zones=[];var q=document.querySelectorAll('h1,h2,h3,p,a,button,input,select,label,li,span,.price'),i,r;
    for(i=0;i<q.length&&zones.length<250;i++){r=q[i].getBoundingClientRect();
      if(r.width&&r.height&&r.bottom>0&&r.top<H*.8&&r.width*r.height<W*H*.2)zones.push(r);}}
  function gene(x,y,k){for(var i=0;i<zones.length;i++){var r=zones[i];if(x+k>r.left&&x-k<r.right&&y+k>r.top&&y-k<r.bottom)return 1;}return 0;}
  function placer(e,debut){var m=1e9,i,j,x,n;for(i=0;i<14;i++){x=W*(.04+Math.random()*.92);n=Math.random();
      for(j=1;j<7;j++)n+=gene(x,H*j*.11,e.k);
      for(j=0;j<et.length;j++)if(et[j]!==e&&Math.abs(et[j].x-x)<W*.12)n+=9;
      if(n<m){m=n;e.x=x;}}
    e.y=H*(debut?Math.random()*.5:.02);e.o=0;}
  function etoiler(){et=[];if(!accueil)return;reperer();var n=W<768?2:4,s=dessin(),i,e;
    for(i=0;i<n;i++){e={s:s,k:W<768?13:20+Math.random()*6,v:15+Math.random()*9,p:Math.random()*6.3,t:Math.random()*1};et.push(e);placer(e,1);}}
  function etoiles(d,t){if(!et.length||scrollY>H*.5)return;if(t-zt>400){zt=t;reperer();}
    for(var i=0;i<et.length;i++){var e=et[i],q,k,b;e.y+=e.v*d;e.p+=d*.5;e.x+=Math.sin(e.p)*5*d;e.t+=d*.12;q=e.y/(H*.7);
      if(q>=1){placer(e);continue;}
      k=e.k*(.4+.6*q);b=gene(e.x,e.y,k+4)?0:Math.min(1,q*6,(1-q)*4)*.8;e.o+=(b-e.o)*Math.min(1,d*(b<e.o?7:2));
      if(e.o<.02)continue;g.save();g.globalAlpha=e.o;g.translate(e.x,e.y);g.rotate(e.t);g.drawImage(e.s,-k,-k,k*2,k*2);g.restore();}}
  function semer(){var n=W<768?28:60,i,r;fl=[];for(i=0;i<n;i++){r=1.4+Math.random()*(W<768?2.2:3);
    fl.push({x:Math.random()*W,y:Math.random()*H,r:r,s:flocon(r*2),v:16+r*11,p:Math.random()*6.3,a:.55+Math.random()*.4});}etoiler();}
  function pas(t){raf=requestAnimationFrame(pas);var d=Math.min((t-av)/1000,.05);if(t-av<30)return;av=t;g.clearRect(0,0,W,H);
    for(var i=0;i<fl.length;i++){var f=fl[i],k=f.r*4;f.y+=f.v*d;f.p+=d*.7;f.x+=Math.sin(f.p)*f.r*5*d;
      if(f.y>H+k){f.y=-k;f.x=Math.random()*W;}g.globalAlpha=f.a;g.drawImage(f.s,f.x-k/2,f.y-k/2,k,k);}etoiles(d,t);}
  function aller(){if(c&&!raf&&!document.hidden){av=performance.now();raf=requestAnimationFrame(pas);}}
  function pause(){cancelAnimationFrame(raf);raf=0;}
  function go(){
    if(!calme){c=document.createElement('canvas');g=c.getContext('2d');if(!g){c=null;}else{
      c.setAttribute('aria-hidden','true');c.style.cssText='position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:900';
      document.body.appendChild(c);taille();semer();aller();
      document.addEventListener('visibilitychange',function(){document.hidden?pause():aller();});
      var l=W;addEventListener('resize',function(){var large=innerWidth!==l;l=innerWidth;taille();if(large)semer();},{passive:true});}}
    var b=document.createElement('div');b.id='a2t-voeux';b.setAttribute('role','note');
    b.style.cssText='position:fixed;left:12px;bottom:14px;z-index:901;display:flex;align-items:center;gap:6px;background:#1e2326;color:#fff;border:1px solid #b08d57;border-radius:8px;padding:4px 4px 4px 14px;font-size:14px;line-height:1.3;max-width:min(270px,calc(100vw - 110px));box-shadow:0 4px 14px rgba(0,0,0,.25)';
    var s=document.createElement('span');s.style.color='#fff';s.textContent=now<AN?'❄ Joyeuses fêtes et bonne année 2027':'❄ Bonne année 2027';
    var x=document.createElement('button');x.type='button';x.textContent='×';x.setAttribute('aria-label','Fermer et arrêter la neige');x.title='Arrêter la neige';
    x.style.cssText='flex:none;width:36px;height:36px;min-width:36px;padding:0;margin:0;border:0;background:transparent;color:#fff;font-size:22px;line-height:1;cursor:pointer';
    x.onclick=function(){pause();if(c)c.remove();c=null;b.remove();try{sessionStorage.setItem('a2t-neige','0');}catch(e){}};
    b.appendChild(s);b.appendChild(x);document.body.appendChild(b);
  }
  function tard(){setTimeout(go,1200);}
  if(document.readyState==='complete')tard();else addEventListener('load',tard);
})();
