'use strict';
const gallery=document.getElementById('gallery');
function validHttps(url){try{return new URL(url).protocol==='https:'}catch(_){return false}}
function mediaSrc(path){try{const url=new URL(path,location.href);return url.protocol==='https:'||url.protocol==='http:'&&url.hostname==='localhost'?url.href:null}catch(_){return null}}
async function load(){
 try {
  const response=await fetch('./data/schedules.json',{cache:'no-store'});
  if(!response.ok)throw Error('Instagram feed unavailable');
  const data=await response.json();
  if(data.profileUrl&&validHttps(data.profileUrl)){const a=document.getElementById('instagram');a.href=data.profileUrl;a.hidden=false}
  if(!Array.isArray(data.items)||!data.items.length)return;
  gallery.replaceChildren();
  data.items.slice(0,1).forEach((item)=>{
   if(!Array.isArray(item.images)||!item.images.length)return;
   const article=document.createElement('article'),h=document.createElement('h2');
   h.textContent='LATEST INSTAGRAM POST · '+(item.date||'');article.appendChild(h);
   item.images.forEach((name,j)=>{
    const src=mediaSrc(name);if(!src)return;
    const figure=document.createElement('figure'),img=document.createElement('img');
    img.src=src;img.alt='Free Couch Instagram image '+(j+1)+' posted '+(item.date||'recently');
    img.loading=j===0?'eager':'lazy';figure.appendChild(img);article.appendChild(figure);
   });
   const meta=document.createElement('div');meta.className='meta';
   const when=document.createElement('span');when.textContent=item.date||'';meta.appendChild(when);
   if(validHttps(item.postUrl)){const a=document.createElement('a');a.href=item.postUrl;a.target='_blank';a.rel='noopener noreferrer';a.textContent='Original Instagram post ↗';meta.appendChild(a)}
   article.appendChild(meta);gallery.appendChild(article);
  });
 } catch(err){console.warn('Instagram gallery:',err.message)}
}
load();
