(function(){document.documentElement.classList.add('js');
document.addEventListener('DOMContentLoaded',function(){document.querySelectorAll('.zmenu').forEach(function(m){var b=m.querySelector('.zmenu-btn');if(!b)return;b.hidden=false;
function set(o){m.classList.toggle('open',o);b.setAttribute('aria-expanded',o?'true':'false');}
b.addEventListener('click',function(e){e.stopPropagation();set(!m.classList.contains('open'));});
document.addEventListener('click',function(e){if(!m.contains(e.target))set(false);});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&m.classList.contains('open')){set(false);b.focus();}});
m.querySelectorAll('ul a').forEach(function(a){a.addEventListener('click',function(){set(false);});});});});})();
