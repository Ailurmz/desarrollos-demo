/* Escena protagonista: dibuja en un canvas el cuadro que corresponde al scroll. */
(function(){
  'use strict';
  var calma=matchMedia('(prefers-reduced-motion: reduce)'), vertical=matchMedia('(max-width: 767px), (max-aspect-ratio: 4/5)'), telefono=matchMedia('(max-width: 599px)');
  function mezcla(a,b,t){return a.map(function(v,i){return Math.round(v+(b[i]-v)*t)})}
  function css(c){return 'rgb('+c.join(',')+')'}
  function paso(a,b,x){x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)}
  // progreso, fondo, color de la marca
  var LUZ=[[0,[235,230,220],[110,93,77]],[.24,[221,212,197],[110,93,77]],[.52,[212,200,181],[100,83,68]],[.74,[205,191,171],[92,75,61]],[.93,[75,58,47],[216,203,182]],[1,[75,58,47],[216,203,182]]];
  var TRAMOS=[[-1,-.5,.10,.15],[.19,.24,.40,.45],[.51,.57,.76,.81],[.85,.90,2,3]], DESTINOS=[0,.32,.72,1];

  function iniciar(sec){
    var fijo=sec.querySelector('.ct-corte__fijo'), cv=sec.querySelector('canvas'), cx=cv.getContext('2d'), poster=sec.querySelector('.ct-corte__poster'), marca=sec.querySelector('.ct-corte__marca');
    var etapas=[].slice.call(sec.querySelectorAll('.ct-etapa')), botones=[].slice.call(sec.querySelectorAll('.ct-corte__indice button')), cab=document.querySelector('.ct-cab');
    var juego=null, lote=0, meta=0, pos=0, raf=0, visto=true, ultimo=-1, W=0,H=0;

    function cargar(){
      var tipo=telefono.matches?'m':'d', n=+sec.dataset[tipo+'Cuadros'], id=++lote, img=new Array(n), orden=[], ya={}, liviano=navigator.connection&&navigator.connection.saveData;
      juego={img:img,n:n,tipo:tipo}; ultimo=-1;
      [16,8,4,2].concat(liviano?[]:[1]).forEach(function(s){for(var i=0;i<n;i+=s)if(!ya[i]){ya[i]=1;orden.push(i)}}); if(!ya[n-1])orden.splice(2,0,n-1);
      var k=0;
      function otra(){
        if(id!==lote||k>=orden.length)return; var i=orden[k++], im=new Image(); im.decoding='async';
        im.onload=function(){(im.decode?im.decode().catch(function(){}):Promise.resolve()).then(function(){if(id!==lote)return;img[i]=im;if(i===0||Math.abs(i-cuadro())<17){ultimo=-1;pedir()}otra()})};
        im.onerror=otra; im.src=sec.dataset.ruta+tipo+'/'+String(i).padStart(3,'0')+'.webp';
      }
      for(var c=0;c<6;c++)otra();
    }
    function cuadro(){return Math.round(pos*(juego.n-1))}
    function cercano(i){for(var d=0;d<juego.n;d++){if(juego.img[i-d])return i-d;if(juego.img[i+d])return i+d}return -1}
    function medir(){var r=Math.min(devicePixelRatio||1,2);W=fijo.clientWidth;H=fijo.clientHeight;cv.width=W*r;cv.height=H*r;cx.setTransform(r,0,0,r,0,0);cx.imageSmoothingQuality='high';ultimo=-1}
    function dibujar(){
      var i=cercano(cuadro()); if(i<0||i===ultimo)return; ultimo=i; var im=juego.img[i], w,h,x,y;
      if(juego.tipo==='m'){w=Math.min(W,(H-300)*.824);h=w*im.height/im.width;x=(W-w)/2;y=80}
      else if(vertical.matches){h=Math.min(W*.878,H*.56);w=h*im.width/im.height;x=(W-w)/2;y=110}
      else{h=Math.min(H*.92,W*.574);w=h*im.width/im.height;x=W*.62-w/2;y=H*1.02-h}
      cx.clearRect(0,0,W,H);cx.drawImage(im,x,y,w,h);
      if(juego.tipo==='m'&&w<W-2){var g=cx.createLinearGradient(x,0,x+w,0);g.addColorStop(0,'transparent');g.addColorStop(.1,'#000');g.addColorStop(.9,'#000');g.addColorStop(1,'transparent');cx.globalCompositeOperation='destination-in';cx.fillStyle=g;cx.fillRect(0,0,W,H);cx.globalCompositeOperation='source-over'}
      if(poster){poster.style.visibility='hidden'}
    }
    function pintar(){
      var i=0;while(i<LUZ.length-2&&pos>LUZ[i+1][0])i++; var a=LUZ[i],b=LUZ[i+1],t=paso(a[0],b[0],pos);
      fijo.style.backgroundColor=css(mezcla(a[1],b[1],t)); marca.style.color=css(mezcla(a[2],b[2],t)); marca.style.transform='translateY('+(pos*-2.5)+'vh)';
      var actual=0;
      etapas.forEach(function(e,j){var q=TRAMOS[j], en=paso(q[0],q[1],pos), sa=paso(q[2],q[3],pos), o=en*(1-sa); e.style.opacity=o; e.style.transform='translateX('+((1-en)*-48+sa*48)+'px)'; e.style.visibility=o>.02?'visible':'hidden'; if(pos>=q[0])actual=j});
      botones.forEach(function(b,j){j===actual?b.setAttribute('aria-current','step'):b.removeAttribute('aria-current')});
      var osc=pos>.835; fijo.dataset.tema=osc?'oscuro':'claro'; fijo.style.color=osc?'var(--c-lino)':'var(--c-tinta)'; sec.dataset.tema=fijo.dataset.tema; if(cab&&sec.getBoundingClientRect().bottom>60)cab.dataset.tema=fijo.dataset.tema;
    }
    function lazo(){raf=0; var d=meta-pos; pos=Math.abs(d)<.0006?meta:pos+d*.16; pintar(); dibujar(); if(pos!==meta&&visto)raf=requestAnimationFrame(lazo)}
    function pedir(){if(!raf)raf=requestAnimationFrame(lazo)}
    function leer(){var r=sec.getBoundingClientRect(), t=r.height-innerHeight; meta=Math.min(1,Math.max(0,-r.top/t)); if(visto)pedir()}
    function saltar(){leer();pos=meta;ultimo=-1;pedir()}

    botones.forEach(function(b,j){b.addEventListener('click',function(){var r=sec.getBoundingClientRect();scrollTo({top:r.top+scrollY+(r.height-innerHeight)*DESTINOS[j],behavior:'smooth'})})});
    addEventListener('scroll',leer,{passive:true});
    addEventListener('pageshow',saltar);
    new ResizeObserver(function(){medir();leer();pedir()}).observe(fijo);
    new IntersectionObserver(function(e){visto=e[0].isIntersecting;if(visto)leer()}).observe(sec);
    [vertical,telefono].forEach(function(q){q.addEventListener('change',function(){if(poster)poster.style.visibility='';cargar();medir();leer()})});
    cargar();medir();saltar();
  }
  if(!calma.matches)document.querySelectorAll('.ct-corte').forEach(iniciar);
  calma.addEventListener('change',function(){location.reload()});
})();
