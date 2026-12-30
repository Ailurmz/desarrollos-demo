(function(){
  'use strict';
  var $=function(s,c){return [].slice.call((c||document).querySelectorAll(s))}, calma=matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Cabecera: tema segun la seccion, se esconde al bajar */
  var cab=document.querySelector('.ct-cab');
  if(cab){
    var zonas=$('main > [data-tema], main > * > [data-tema]').filter(function(e){return !e.classList.contains('ct-corte__fijo')}), antes=scrollY, corte=document.querySelector('.viva .ct-corte'), espera=0;
    var mirar=function(){ espera=0; var y=scrollY, z=zonas.filter(function(e){var r=e.getBoundingClientRect();return r.top<=40&&r.bottom>40})[0]; if(z)cab.dataset.tema=z.dataset.tema;
      var fuera=corte?corte.getBoundingClientRect().bottom<=innerHeight*.6:y>30; cab.classList.toggle('es-solida',fuera);
      if(Math.abs(y-antes)>6){cab.classList.toggle('es-oculta',y>antes&&fuera&&y>200);antes=y} };
    addEventListener('scroll',function(){if(!espera)espera=requestAnimationFrame(mirar)},{passive:true}); mirar();
  }
  /* Menu movil */
  var menu=document.querySelector('.ct-menu'), abre=document.querySelector('.ct-menu-btn');
  if(menu&&abre){ abre.addEventListener('click',function(){menu.showModal()}); menu.addEventListener('click',function(e){if(e.target.closest('a,.ct-cerrar'))menu.close()}); matchMedia('(min-width:1024px)').addEventListener('change',function(e){if(e.matches&&menu.open)menu.close()}) }

  /* Apariciones: losas que se corren */
  if(!calma)$('.ct-losas').forEach(function(l){for(var n=0;n<5;n++){var i=document.createElement('i');i.style.setProperty('--n',n);i.setAttribute('aria-hidden','true');l.appendChild(i)}});
  var ver=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('es-visto');ver.unobserve(e.target)}})},{threshold:.12});
  $('.ct-losas,.ct-corre').forEach(function(e){ver.observe(e)});
  var act=new IntersectionObserver(function(es){es.forEach(function(e){e.target.classList.toggle('es-activa',e.isIntersecting)})}); $('.ct-cinta').forEach(function(e){act.observe(e)});

  /* Rieles */
  $('[data-riel]').forEach(function(s){
    var r=s.querySelector('.ct-riel'), b=$('.ct-flecha',s); if(!r||b.length<2)return;
    var pasoX=function(){var l=r.children;return l.length>1?l[1].offsetLeft-l[0].offsetLeft:r.clientWidth};
    b.forEach(function(x,i){x.addEventListener('click',function(){r.scrollBy({left:(i?1:-1)*pasoX(),behavior:calma?'auto':'smooth'})})});
    var est=function(){b[0].disabled=r.scrollLeft<8;b[1].disabled=r.scrollLeft>r.scrollWidth-r.clientWidth-8}; r.addEventListener('scroll',est,{passive:true}); addEventListener('resize',est); est();
  });

  /* Formulario: valida y simula el envio */
  $('[data-form]').forEach(function(f){
    f.noValidate=true;
    var reglas={nombre:function(v){return v.trim().length<2&&'Decinos tu nombre.'},contacto:function(v){v=v.trim();return !(/^\S+@\S+\.\S{2,}$/.test(v)||v.replace(/\D/g,'').length>=8&&/^[\d\s()+.-]+$/.test(v))&&'Dejanos un mail válido o un teléfono con código de área.'},mensaje:function(v){return v.trim().length<5&&'Contanos en una línea qué estás buscando.'}};
    function revisar(n){var c=f.elements[n],m=reglas[n](c.value)||'',e=document.getElementById(c.getAttribute('aria-describedby').split(' ')[0]);e.textContent=m;m?c.setAttribute('aria-invalid','true'):c.removeAttribute('aria-invalid');return !m}
    Object.keys(reglas).forEach(function(n){f.elements[n].addEventListener('blur',function(){if(this.value)revisar(n)});f.elements[n].addEventListener('input',function(){if(this.getAttribute('aria-invalid'))revisar(n)})});
    f.addEventListener('submit',function(e){
      e.preventDefault(); var mal=Object.keys(reglas).filter(function(n){return !revisar(n)}); if(mal.length){f.elements[mal[0]].focus();return}
      var b=f.querySelector('[type=submit]'); if(b.getAttribute('aria-busy'))return; b.setAttribute('aria-busy','true'); b.querySelector('span').textContent='Enviando…';
      setTimeout(function(){var d=document.createElement('div');d.className='ct-exito';d.tabIndex=-1;d.setAttribute('role','status');var h=document.createElement('h3');h.textContent='Gracias, '+f.elements.nombre.value.trim().split(/\s+/)[0]+'.';var p=document.createElement('p');p.textContent='Tu consulta quedó lista. Esto es una demo: el envío está simulado y no llegó a nadie.';var o=document.createElement('button');o.type='button';o.className='ct-boton';o.textContent='Escribir otra consulta';o.onclick=function(){f.reset();b.removeAttribute('aria-busy');b.querySelector('span').textContent='Enviar consulta';d.replaceWith(f);f.elements.nombre.focus()};d.append(h,p,o);f.replaceWith(d);d.focus()},900);
    });
  });
})();
