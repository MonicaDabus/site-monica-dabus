/* Site da Mônica Dabus.
   Conteúdo editável pelo painel (Pages CMS) fica em dados/*.json e é lido aqui.
   Cada página já vem com uma versão escrita no HTML; se a leitura falhar
   (por exemplo, abrindo o arquivo direto do computador), essa versão continua valendo. */
(()=>{
const ROOT=document.documentElement.dataset.root||"";
const $=id=>document.getElementById(id);
const esc=t=>String(t??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const url=u=>{u=String(u||"").trim();return /^https?:\/\//i.test(u)?u:""};
const img=u=>{u=String(u||"").trim();if(!u)return"";if(/^https?:\/\//i.test(u))return u;return ROOT+u.replace(/^\/+/,"")};
const fixHtml=h=>String(h||"").replace(/(src|href)="\/(?!\/)/g,'$1="'+ROOT).replace(/<script[\s\S]*?<\/script>/gi,"").replace(/\son\w+="[^"]*"/gi,"");
const MES=["janeiro","fevereiro","março","abril","maio","junho","julho","agosto","setembro","outubro","novembro","dezembro"];
const dt=d=>{const m=/^(\d{4})-(\d{2})-(\d{2})/.exec(d||"");return m?`${+m[3]} de ${MES[m[2]-1]} de ${m[1]}`:""};
const ano=d=>(/^(\d{4})/.exec(d||"")||[])[1]||"";
const hoje=new Date().toISOString().slice(0,10);
const norm=s=>String(s||"").normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLowerCase();
const yt=u=>{const m=/(?:youtube\.com\/(?:watch\?v=|shorts\/|live\/|embed\/)|youtu\.be\/)([\w-]{11})/.exec(u||"");return m?m[1]:""};
const get=f=>fetch(ROOT+"dados/"+f+".json",{cache:"no-cache"}).then(r=>r.ok?r.json():null).catch(()=>null);
const vivos=a=>Array.isArray(a)?a.filter(x=>x&&(x.titulo||x.nome||x.texto)):[];
const recentes=a=>[...a].sort((x,y)=>String(y.data||"").localeCompare(String(x.data||"")));

/* janela de leitura e vídeo */
const rd=$("rd");
const abrir=({k,t,foto,video,html,link})=>{
 if(!rd){if(link)window.open(link,"_blank","noopener");return}
 $("rdk").textContent=k||"";$("rdt").textContent=t||"";
 $("rdm").innerHTML=video?`<div class="vid"><iframe src="https://www.youtube-nocookie.com/embed/${video}" title="${esc(t)}" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe></div>`:(foto?`<img class="hero-ph" src="${esc(foto)}" alt="">`:"");
 $("rdb").innerHTML=html||"";
 rd.showModal?rd.showModal():rd.setAttribute("open","");rd.querySelector(".txt").scrollTop=0};
if(rd){$("rdx").addEventListener("click",()=>rd.close());rd.addEventListener("click",e=>{if(e.target===rd)rd.close()});rd.addEventListener("close",()=>{$("rdm").innerHTML=""})}

/* lista de vídeos e palestras */
const videoItem=(p,i)=>{const v=yt(p.link),l=url(p.link);
 const meta=[p.tipo,ano(p.data)].filter(Boolean).join(" · ");
 const t=v?`<button class="t" type="button" data-v="${i}">${esc(p.titulo)}</button>`:(l?`<a class="t" href="${esc(l)}" target="_blank" rel="noopener">${esc(p.titulo)}</a>`:`<b>${esc(p.titulo)}</b>`);
 return `<li><span class="meta">${esc(meta)}</span><div>${t}${p.descricao?`<p>${esc(p.descricao)}</p>`:""}</div></li>`};
const ligaVideos=(ul,L)=>ul.addEventListener("click",e=>{const b=e.target.closest("[data-v]");if(!b)return;const p=L[+b.dataset.v];
 abrir({k:[p.tipo,dt(p.data)].filter(Boolean).join(" · "),t:p.titulo,video:yt(p.link),html:p.descricao?`<p>${esc(p.descricao)}</p>`:"",link:url(p.link)})});
const pressItem=e=>{const l=url(e.link);return `<li><span class="meta">${esc([e.veiculo,ano(e.data)].filter(Boolean).join(" · "))}</span><div>${l?`<a class="t" href="${esc(l)}" target="_blank" rel="noopener">${esc(e.titulo)}</a>`:`<b>${esc(e.titulo)}</b>`}</div></li>`};

Promise.all(["mensagem-da-semana","reflexoes","palestras","agenda","imprensa","cartas"].map(get)).then(([msg,ref,pal,ag,imp,car])=>{
 if(msg&&msg.texto&&$("msg-t")){$("msg-t").textContent="“"+String(msg.texto).trim().replace(/^["“”]+|["“”]+$/g,"")+"”";$("msg-f").textContent=msg.fonte||""}

 if(imp&&$("imprensa")){const L=recentes(vivos(imp));if(L.length)$("imprensa").innerHTML=L.map(pressItem).join("")}

 const P=pal?recentes(vivos(pal).filter(p=>!p.exemplo)):null;
 if(P&&$("palestras")){const ul=$("palestras");if(P.length){ul.innerHTML=P.map(videoItem).join("");ligaVideos(ul,P)}}
 else if($("palestras")){ /* versão escrita no HTML: liga os botões usando os dados embutidos */ }

 /* página de um livro: vídeos e matérias que citam o livro */
 const bm=$("book-media");
 if(bm){const nome=norm(bm.dataset.book),hit=x=>norm(x.titulo+" "+(x.descricao||"")).includes(nome);
  const V=P?P.filter(hit):[],I=imp?recentes(vivos(imp)).filter(hit):[];
  if(V.length||I.length){const ul=$("book-media-list");ul.innerHTML=V.map(videoItem).join("")+I.map(pressItem).join("");ligaVideos(ul,V);bm.hidden=false}}

 if(ref&&$("reflexoes")){const L=recentes(vivos(ref).filter(r=>!r.exemplo));
  if(L.length){const ul=$("reflexoes");
   ul.innerHTML=L.map((r,i)=>`<li><span class="meta">${esc([r.tema,dt(r.data)].filter(Boolean).join(" · "))}</span><div><button class="t" type="button" data-r="${i}">${esc(r.titulo)}</button>${r.resumo?`<p>${esc(r.resumo)}</p>`:""}</div></li>`).join("");
   ul.addEventListener("click",e=>{const b=e.target.closest("[data-r]");if(!b)return;const r=L[+b.dataset.r];
    abrir({k:[r.tema||"Reflexão",dt(r.data)].filter(Boolean).join(" · "),t:r.titulo,foto:img(r.foto),html:r.texto?fixHtml(r.texto):`<p>${esc(r.resumo)}</p>`})});
   ul.hidden=false;$("reflexoes-convite").hidden=true}}

 if(ag&&$("agenda")){const L=vivos(ag).filter(e=>!e.data||String(e.data).slice(0,10)>=hoje).sort((x,y)=>String(x.data||"").localeCompare(String(y.data||"")));
  if(L.length){$("agenda").innerHTML=L.map(e=>`<li><span class="meta">${esc([dt(e.data),e.horario].filter(Boolean).join(", "))}</span><div><b>${esc(e.titulo)}</b>${e.local?`<p>${esc(e.local)}</p>`:""}${e.descricao?`<p>${esc(e.descricao)}</p>`:""}${url(e.link)?`<p><a href="${esc(url(e.link))}" target="_blank" rel="noopener">Mais informações</a></p>`:""}</div></li>`).join("");$("agenda").hidden=false;$("agenda-convite").hidden=true}}

 if(car&&$("cartas")){const L=vivos(car);
  if(L.length){$("cartas").innerHTML=L.slice(-4).reverse().map(e=>`<li><span class="meta">${esc([e.nome,e.cidade].filter(Boolean).join(", "))}</span><div><p class="quote" style="font-size:24px">“${esc(e.texto)}”</p></div></li>`).join("");$("cartas").hidden=false}}
});

/* formulário de contato: o envio ainda não está ligado a um e-mail */
const f=$("contato-form");
if(f){const q=new URLSearchParams(location.search).get("assunto");if(q){const s=$("assunto");[...s.options].forEach(o=>{if(o.text===q)s.value=o.value})}
 f.addEventListener("submit",e=>{e.preventDefault();if(!f.reportValidity())return;const st=$("status");st.style.display="block";st.focus()})}
})();

/* fotos de viagem ampliadas */
(()=>{const d=document.getElementById("ft");if(!d)return;let L=[],i=0;const im=document.getElementById("fti"),cp=document.getElementById("ftc");
const mostra=k=>{i=(k+L.length)%L.length;const a=L[i],img=a.querySelector("img");im.src=a.getAttribute("href");im.alt=img.alt;cp.textContent=img.alt};
document.addEventListener("click",e=>{const a=e.target.closest("a[data-foto]");if(!a||!d.showModal)return;e.preventDefault();L=[...a.closest("ul").querySelectorAll("a[data-foto]")];mostra(L.indexOf(a));d.showModal()});
document.getElementById("ftx").addEventListener("click",()=>d.close());document.getElementById("ftp").addEventListener("click",()=>mostra(i-1));document.getElementById("ftn").addEventListener("click",()=>mostra(i+1));
d.addEventListener("click",e=>{if(e.target===d)d.close()});d.addEventListener("keydown",e=>{if(e.key==="ArrowLeft")mostra(i-1);if(e.key==="ArrowRight")mostra(i+1)});
let x0=null;d.addEventListener("touchstart",e=>{x0=e.touches[0].clientX},{passive:true});d.addEventListener("touchend",e=>{if(x0===null)return;const dx=e.changedTouches[0].clientX-x0;if(Math.abs(dx)>50)mostra(dx<0?i+1:i-1);x0=null})})();
