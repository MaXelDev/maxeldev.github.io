const $=q=>document.querySelector(q),S=$('#s'),T=$('.texte'),Dk=$('.dock'),G=$('.grille'),F=$('dialog'),PLACES=4;let n=0,x0=null;
const mod=i=>(i+PROJETS.length)%PROJETS.length;
S.innerHTML=PROJETS.map(p=>`<div class="obj">${p.objet}</div>`).join('');
G.innerHTML=PROJETS.map(p=>`<button><span class="case">${p.icone}</span>${p.nom}</button>`).join('');
// Barre : 4 projets au plus, puis la grille. Un projet ouvert hors de la barre y prend la dernière place.
[...G.children].forEach((b,i)=>b.style.setProperty('--c1',PROJETS[i].couleur));
const tout=PROJETS.length>PLACES+1;
Dk.innerHTML='<button class="case"></button>'.repeat(tout?PLACES:PROJETS.length)+(tout?'<button class="case" aria-label="'+$('#tt').textContent+'" aria-haspopup="dialog"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="3" y="3" width="8" height="8" rx="2.5"/><rect x="13" y="3" width="8" height="8" rx="2.5"/><rect x="3" y="13" width="8" height="8" rx="2.5"/><rect x="13" y="13" width="8" height="8" rx="2.5"/></svg></button>':'');
const B=[...Dk.children].slice(0,tout?PLACES:undefined),O=[...S.children];
function va(i){
  n=mod(i);const p=PROJETS[n];
  O.forEach((o,k)=>{o.classList.toggle('la',k===n);o.style.setProperty('--c',k<n?-1:1)});
  B.forEach((b,k)=>{const j=tout&&k===PLACES-1&&n>=PLACES?n:k,q=PROJETS[j];if(b.dataset.j!==String(j)){b.dataset.j=j;b.innerHTML=q.icone;b.setAttribute('aria-label',q.nom);b.style.setProperty('--c1',q.couleur)}b.setAttribute('aria-pressed',j===n)});
  [...G.children].forEach((b,k)=>b.setAttribute('aria-current',k===n));
  document.body.style.setProperty('--a',p.couleur);
  T.children[0].textContent=p.nom;T.children[1].textContent=p.texte;T.children[2].textContent=p.bouton;T.children[2].href=p.lien;
}
B.forEach(b=>b.onclick=()=>va(+b.dataset.j));if(tout)Dk.lastChild.onclick=()=>F.showModal();
[...G.children].forEach((b,i)=>b.onclick=()=>{va(i);F.close()});$('.haut button').onclick=()=>F.close();F.onclick=e=>{if(e.target===F){const r=F.getBoundingClientRect();if(e.clientY<r.top||e.clientY>r.bottom||e.clientX<r.left||e.clientX>r.right)F.close()}};
S.ondragstart=e=>e.preventDefault();
S.onpointerdown=e=>{x0=e.clientX;S.setPointerCapture(e.pointerId)};
S.onpointermove=e=>{if(x0===null&&e.pointerType!=='mouse')return;const r=S.getBoundingClientRect();S.style.setProperty('--rx',((e.clientX-r.left)/r.width-.5)*26);S.style.setProperty('--ry',(.5-(e.clientY-r.top)/r.height)*14)};
S.onpointerup=S.onpointercancel=e=>{if(x0!==null&&Math.abs(e.clientX-x0)>50)va(n+(e.clientX<x0?1:-1));x0=null;S.style.setProperty('--rx',0);S.style.setProperty('--ry',0)};
va(0);requestAnimationFrame(()=>requestAnimationFrame(()=>document.body.classList.remove('neuf')));
