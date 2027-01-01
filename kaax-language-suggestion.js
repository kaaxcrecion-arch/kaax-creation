(()=>{'use strict';
 if(location.pathname!=='/'||document.documentElement.lang.toLowerCase()!=='es')return;
 const canonical=document.querySelector('link[rel="canonical"]');if(!canonical)return;
 const origin=new URL(canonical.href);if(origin.pathname!=='/')return;
 const normalize=v=>typeof v==='string'?v.trim().replaceAll('_','-').toLowerCase():'';
 const links=new Map();
 for(const el of document.querySelectorAll('link[rel="alternate"][hreflang]')){
  const code=normalize(el.hreflang),url=new URL(el.href);
  if(code==='x-default'||url.origin!==origin.origin||!/^\/(?:[a-z-]+\/)?$/.test(url.pathname))continue;
  links.set(code,url.pathname);
 }
 const key='kaax-language-suggestion-v1';
 const labels={
  fr:['Voir le site dans votre langue ?','Continuer','Non merci'],
  en:['Would you prefer to browse in your language?','Continue','Not now'],
  it:['Preferisci consultare il sito nella tua lingua?','Continua','Non ora'],
  de:['Möchten Sie die Website in Ihrer Sprache lesen?','Weiter','Nein, danke'],
  ru:['Хотите открыть сайт на вашем языке?','Продолжить','Не сейчас'],
  pt:['Prefere consultar o site no seu idioma?','Continuar','Agora não']
 };
 let chosen;
 for(const raw of navigator.languages?.length?navigator.languages:[navigator.language]){
  const code=normalize(raw);if(!code)continue;
  const base=code.split('-')[0];if(links.has(code)){chosen=code;break}
  if(links.has(base)){chosen=base;break}
 }
 if(!chosen||links.get(chosen)==='/'||!labels[chosen])return;
 let saved;try{saved=JSON.parse(localStorage.getItem(key)||'null')}catch{}
 if(saved?.locale===chosen&&(saved.action==='dismissed'||saved.action==='selected'))return;
 const nav=document.querySelector('#navbar'),hero=document.querySelector('section.hero');if(!nav||!hero)return;
 const path=links.get(chosen),copy=labels[chosen],options=[...document.querySelectorAll('.lang-dropdown-item[href]')];
 const option=options.find(a=>new URL(a.getAttribute('href'),location.origin).pathname===path);
 const banner=document.createElement('aside');banner.id='kaax-language-suggestion';banner.lang=chosen;banner.setAttribute('aria-label',copy[0]);banner.style.cssText='position:relative;display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:8px 12px;background:#0D0D0D;color:#FAF7F0;border-bottom:1px solid #C9A84C;padding:10px 12px;font:500 14px/1.35 Inter,Arial,sans-serif;box-sizing:border-box;max-width:100%;';
 const msg=document.createElement('span');msg.textContent=copy[0];
 const link=document.createElement('a');link.id='kaax-language-choice';link.href=path+location.search+location.hash;link.lang=chosen;link.style.cssText='display:inline-flex;align-items:center;justify-content:center;gap:7px;color:#0D0D0D;background:#E8C97A;text-decoration:none;font-weight:700;padding:9px 13px;min-height:40px;max-width:100%;box-sizing:border-box;border-radius:3px;overflow-wrap:anywhere';
 const flag=option?.querySelector('.flag');if(flag){const f=flag.cloneNode(true);f.setAttribute('aria-hidden','true');link.append(f)}
 const name=document.createElement('span');name.textContent=copy[1]+(option?.querySelector('.name')?.textContent?.trim()?' · '+option.querySelector('.name').textContent.trim():'');link.append(name);
 const close=document.createElement('button');close.id='kaax-language-dismiss';close.type='button';close.textContent=copy[2];close.style.cssText='cursor:pointer;border:0;background:transparent;text-decoration:underline;color:#FAF7F0;font:inherit;min-height:40px;padding:9px';
 const remember=action=>{try{localStorage.setItem(key,JSON.stringify({locale:chosen,action}))}catch{}};
 const offset=()=>{banner.style.paddingTop=Math.ceil(nav.getBoundingClientRect().height)+8+'px'};
 link.addEventListener('click',()=>remember('selected'));
 for(const opt of options)opt.addEventListener('click',()=>remember('selected'));
 close.addEventListener('click',()=>{remember('dismissed');window.removeEventListener('resize',offset);banner.remove();document.querySelector('.lang-select-btn')?.focus({preventScroll:true})});
 banner.append(msg,link,close);hero.before(banner);offset();window.addEventListener('resize',offset,{passive:true});
})();
