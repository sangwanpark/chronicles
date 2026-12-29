# PC(폭 1100px 이상) 전용 배치: 위쪽 메뉴 + 오른쪽 고정 설명 창. 좁은 화면에는 영향이 없다.
import re
CSS='''<style>.dnav,#pane{display:none}
@media(min-width:1100px){
html{scroll-padding-top:72px}.home,.more{display:none}
.dnav{display:flex;align-items:center;gap:4px;position:sticky;top:0;z-index:5;height:56px;padding:0 28px;background:var(--bg);border-bottom:1px solid var(--line);font-size:15px;white-space:nowrap}
.dnav a,.dnav b{display:flex;align-items:center;height:40px;padding:0 12px;border-radius:6px;text-decoration:none}.dnav a:hover{background:var(--soft)}.dnav b{background:var(--soft);font-weight:600}.dnav .hub{font:700 18px/1 Hahmlet,serif;margin-right:10px;padding-left:0}.dnav .hub:hover{background:none;text-decoration:underline}.dnav span{flex:1}.dnav .s{color:var(--sub);padding:0 9px}
.shell{display:grid;grid-template-columns:minmax(0,1fr) clamp(350px,27vw,500px)}
.col .band{padding-inline:clamp(28px,3vw,64px)}.in{max-width:1500px}#top.band{padding-top:26px}#top h1{font-size:40px}#top p{max-width:none}
#pane{display:block;position:sticky;top:56px;align-self:start;height:calc(100vh - 56px);overflow-y:auto;padding:26px 28px 40px;background:var(--bg);border-left:1px solid var(--line)}
#pane .bc{font-size:14px;color:var(--sub);margin:0 0 6px}#pane h2{font-size:32px;margin:0 0 4px;color:var(--ink)}#pane .w{font-size:15px;color:var(--c);font-weight:600;margin:0 0 16px}
#pane .d{display:block;background:none;padding:0;margin:0;font-size:16px}#pane .d p{margin:0 0 16px}#pane .d dl{gap:8px 10px}#pane .d dt{font-size:14px;padding-top:1px}
#pane .kv{margin-top:2px}#pane .kv li{padding:5px 0 5px 3.4em;text-indent:-3.4em;border-bottom:1px solid var(--line)}#pane .kv b{width:3.4em}
#pane .ch{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0 0;padding:16px 0 0;border-top:1px solid var(--line)}#pane .ch h3{flex:0 0 100%;font-size:14px;font-weight:500;color:var(--sub);margin:0}
#pane .ch a,#pane button{min-height:38px;padding:6px 12px;border:1px solid var(--line);border-radius:6px;background:none;text-decoration:none;font-size:15px;cursor:pointer}#pane .ch a:hover,#pane button:hover{background:var(--soft)}#pane button{margin-top:18px}
.show>details>.d{display:none}.sel>details>summary{background:light-dark(#ffe1d8,#5b2c20)}
#map g.on circle{fill:#fff;r:6.5px}#map g.on text{font-weight:600;text-decoration:underline;text-underline-offset:4px}
}
@media(min-width:1100px) and (max-width:1360px){.dnav .s{display:none}}
</style></head>'''
JS='''<script>
{
// PC에서는 누른 항목을 오른쪽 창에 보여 주고 화면은 움직이지 않는다
const wide=matchMedia('(min-width:1100px)'),pane=document.getElementById('pane'),T=id=>document.getElementById('t-'+id);let cur='';
const mark=()=>document.querySelectorAll('#map [data-go]').forEach(g=>g.classList.toggle('on',g.dataset.go==cur));
const el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x)e.textContent=x;return e};
const title=l=>l.querySelector('summary b').textContent;
const show=id=>{const l=T(id);if(!l)return;cur=id;document.querySelectorAll('.sel').forEach(x=>x.classList.remove('sel'));l.classList.add('sel');mark();
const f=l.closest('.f'),up=[];for(let p=l.parentElement.closest('li');p;p=p.parentElement.closest('li'))up.unshift(title(p));up.unshift(f.querySelector('h3').textContent);
pane.style.setProperty('--c',f.style.getPropertyValue('--c'));
const kids=[...l.querySelectorAll(':scope>details>ul>li')],ch=el('div','ch');if(kids.length){ch.append(el('h3','','아래 항목'));kids.forEach(k=>{const a=el('a','',title(k));a.href='#'+k.id;a.dataset.go=k.id.slice(2);ch.append(a)})}
const b=el('button','','나무에서 위치 보기');b.onclick=()=>{for(let p=l;p;p=p.parentElement.closest('li'))p.querySelector('details').open=true;l.querySelector('summary').scrollIntoView({block:'center'})};
const D=l.querySelector('.d').cloneNode(true);D.querySelectorAll('dt').forEach(t=>{if(t.textContent=='시기'){t.nextElementSibling.remove();t.remove()}});
pane.replaceChildren(el('p','bc',up.join(' › ')),el('h2','',title(l)),el('p','w',l.querySelectorAll('summary>span')[1]?.textContent||''),D,...(kids.length?[ch]:[]),b);pane.scrollTop=0};
document.addEventListener('click',e=>{if(!wide.matches)return;const a=e.target.closest('[data-go]');if(a){e.preventDefault();e.stopPropagation();show(a.dataset.go);return}
const s=e.target.closest('#tree summary');if(s)show(s.closest('li').id.slice(2))},true);
document.getElementById('map').addEventListener('keydown',e=>{const g=e.target.closest('[data-go]');if(wide.matches&&g&&(e.key=='Enter'||e.key==' ')){e.preventDefault();e.stopPropagation();show(g.dataset.go)}},true);
document.getElementById('q').addEventListener('keydown',e=>{if(e.key=='Enter')setTimeout(()=>{const h=document.querySelector('.hit.show');if(h)show(h.id.slice(2))})});
const mo=new MutationObserver(mark);mo.observe(document.getElementById('map'),{childList:true});
show((document.querySelector('#tree .show')||document.querySelector('#tree li')).id.slice(2));
}
</script></body>'''
LAB={'explore':'펼쳐보기','dyn':'왕조 연표','inf':'영향 관계','deb':'논쟁','src':'출처'}
POP={'rel':'신자 수','world':'전환점','korea':'전환점','phil':'던진 물음','art':'알아보는 법'}
def desk(h,key,pages,U,HUB):
    secs=[s for s in re.findall(r'<section class="band" id="(\w+)"',h)]
    assert '이름을 누르면 아래에서 설명이 펼쳐집니다' in h
    h=h.replace('이름을 누르면 아래에서 설명이 펼쳐집니다','이름을 누르면 설명이 펼쳐집니다').replace('왕 이름을 누르면 위의 나무에서 설명이 열립니다','왕 이름을 누르면 설명이 열립니다')
    nav=f'<nav class="dnav" aria-label="연대기 메뉴"><a class="hub" href="{HUB}">연대기 모음</a>'+''.join(f'<b aria-current="page">{t}</b>' if k==key else f'<a href="{U}{u}">{t}</a>' for k,t,u in pages)+'<span></span>'+''.join(f'<a class="s" href="#{s}">{POP[key] if s=="pop" else LAB[s]}</a>' for s in secs)+'</nav>'
    a='<header class="band" id="top">'
    for x in (a,'</main>','</head>','</body>'):assert h.count(x)==1,(x,h.count(x))
    # 색상 변수를 쓰는 #top/#pop 바깥에 메뉴를 둔다
    h=h.replace(a,nav+'<div class="shell"><div class="col">'+a).replace('</main>','</main></div><aside id="pane" aria-label="선택한 항목 설명" aria-live="polite"></aside></div>')
    return h.replace('</head>',CSS).replace('</body>',JS)
