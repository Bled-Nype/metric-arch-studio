(function(){
  var d=document,top=d.getElementById('top');
  function sc(){top&&top.classList.toggle('sc',window.scrollY>10)}sc();addEventListener('scroll',sc,{passive:true});
  var b=d.querySelector('.burger'),n=d.getElementById('nav');
  if(b&&n){b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)});
    n.addEventListener('click',function(e){if(e.target.tagName==='A'){n.classList.remove('open');b.setAttribute('aria-expanded','false')}})}
  d.querySelectorAll('.media img').forEach(function(i){function ok(){i.classList.add('ok')}if(i.complete&&i.naturalWidth)ok();else{i.addEventListener('load',ok);i.addEventListener('error',ok)}});
  var r=d.querySelectorAll('.rv');
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12,rootMargin:'0px 0px -40px 0px'});
    r.forEach(function(x){io.observe(x)});
  }else r.forEach(function(x){x.classList.add('in')});
  var f=d.querySelector('.filters');
  if(f){f.addEventListener('click',function(e){var t=e.target.closest('button');if(!t)return;
    f.querySelectorAll('button').forEach(function(x){x.classList.toggle('on',x===t)});
    var v=t.dataset.f;d.querySelectorAll('#grid .tile').forEach(function(x){x.classList.toggle('hide',v!=='all'&&x.dataset.cat!==v)})})}
})();
