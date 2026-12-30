/* Arma tu casa: elige zona, ambientes, piso y extras; actualiza maqueta, resumen y WhatsApp. */
(function(){
  'use strict';
  document.querySelectorAll('.ct-arma form').forEach(function(f){
    var caja=f.querySelector('.ct-maqueta'), res=f.querySelector('[data-resumen]'), wa=f.querySelector('[data-wa]'), turno=0;
    function val(n){var e=f.querySelector('[name='+n+']:checked');return e?e.value:''}
    function unir(l){return l.length<2?l.join(''):l.slice(0,-1).join(', ')+' y '+l[l.length-1]}
    function texto(){
      var ex=[].map.call(f.querySelectorAll('[name=extra]:checked'),function(e){return e.value});
      return val('ambientes')+' ambientes en '+val('zona')+', con piso de '+val('piso')+(ex.length?(', '+unir(ex)):'')+'.';
    }
    function maqueta(){
      var src=caja.dataset.ruta+'d'+val('ambientes')+'-'+val('piso')+'.webp', id=++turno; if(caja.querySelector('img:not(.sale)').getAttribute('src')===src)return;
      var im=new Image(); im.width=1088; im.height=816; im.alt='Maqueta de '+val('ambientes')+' ambientes con piso de '+val('piso')+', vista desde arriba'; im.className='entra';
      im.onload=function(){ if(id!==turno)return; caja.querySelectorAll('img').forEach(function(v){v.classList.add('sale');v.alt='';setTimeout(function(){v.remove()},600)}); caja.appendChild(im); im.offsetWidth; im.classList.remove('entra') };
      im.src=src;
    }
    function todo(){var t=texto(); res.textContent=t; wa.href='https://wa.me/'+(document.documentElement.dataset.wa||'')+'?text='+encodeURIComponent('Hola, armé mi casa en la web de Cantera: '+t+' ¿Qué opciones tienen?'); maqueta()}
    f.addEventListener('change',todo); f.addEventListener('submit',function(e){e.preventDefault()}); addEventListener('pageshow',todo); todo();
  });
})();
