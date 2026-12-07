(()=>{
document.querySelectorAll('form.lead').forEach(f=>f.addEventListener('submit',e=>{
 const m=f.querySelector('.msg');
 if(!f.reportValidity()){e.preventDefault();return;}
 if(f.action.indexOf('PENDIENTE')>-1){e.preventDefault();m.textContent='El formulario aún no está conectado. Vuelve pronto.';}
}));
const q=document.getElementById('f-q'),u=document.getElementById('f-u');
if(q&&u){const run=()=>document.querySelectorAll('#lista li').forEach(li=>{
 const ok=li.dataset.nombre.includes(q.value.trim().toLowerCase())&&(!u.value||li.dataset.uso===u.value);li.hidden=!ok;});
 q.addEventListener('input',run);u.addEventListener('change',run);}
document.querySelectorAll('.video[data-yt]').forEach(v=>{
 const id=v.dataset.yt;if(!/^[\w-]{11}$/.test(id))return;
 v.innerHTML='<button class="btn" type="button">Reproducir vídeo</button>';
 v.querySelector('button').onclick=()=>{v.innerHTML='<iframe src="https://www.youtube-nocookie.com/embed/'+id+'?autoplay=1" title="Vídeo de TERRA BEATS" allow="autoplay;encrypted-media" allowfullscreen loading="lazy"></iframe>';};
});
if('serviceWorker'in navigator)navigator.serviceWorker.register('/sw.js').catch(()=>{});
})();
