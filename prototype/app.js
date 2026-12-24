// Shopora concept prototype interactions (demo only — no real cart or payment)
document.querySelectorAll('.top nav button').forEach(b=>b.addEventListener('click',()=>{
  document.querySelectorAll('.top nav button').forEach(x=>x.classList.remove('active'));b.classList.add('active');
  const v=b.dataset.show;
  document.getElementById('mobile').style.display=(v==='web')?'none':'flex';
  document.getElementById('web').style.display=(v==='mobile')?'none':'block';
}));
document.querySelectorAll('.chip').forEach(c=>c.addEventListener('click',()=>{
  c.parentElement.querySelectorAll('.chip').forEach(x=>x.classList.remove('on'));c.classList.add('on');
}));
document.querySelectorAll('.add').forEach(b=>b.addEventListener('click',()=>{
  const t=document.querySelector('.toast'); if(t) t.textContent='✓ Added to demo bag';
  b.textContent='✓ Added'; setTimeout(()=>b.textContent='Add to bag',1600);
}));
document.querySelectorAll('.qty').forEach(q=>{
  const [minus,plus]=q.querySelectorAll('button'),n=q.querySelector('span');
  minus.addEventListener('click',()=>n.textContent=Math.max(1,+n.textContent-1));
  plus.addEventListener('click',()=>n.textContent=Math.min(9,+n.textContent+1));
});
const co=document.getElementById('checkout');
if(co)co.addEventListener('click',()=>{document.getElementById('checkoutMsg').textContent='✓ Demo order confirmed — thank you! (No real payment was taken.)';});
