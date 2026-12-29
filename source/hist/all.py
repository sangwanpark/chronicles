import json,re,os
from lib import *
src=open('build.py').read()
T=src[src.index("h=f'''")+6:src.index("</script></body></html>'''")]+"</script></body></html>"
T=T.replace("{open('app.js').read()}","{js}")
base='\n'.join(re.findall(r'<style>(.*?)</style>',open('../religion/index.html').read(),re.S))
meta=json.load(open('meta.json'))
def css(m):
    c=base.replace('#0d3b45',m['deep']).replace('#3a656d',m['grid'])
    return c+'.rl{color:var(--sub);font-size:13px}#pop #ev td{text-align:left}#pop #ev td:first-child{white-space:nowrap;width:9em;color:var(--sub)}\n'+KCSS
R,KL=korea_lines()
EV=[e for r in R for e in r['ev']];nchk=sum(e[4] for e in EV)
LIM='견해가 갈리는 항목과 일부 연대는 아래 자료로 확인했습니다. 그 밖의 연도와 설명은 널리 알려진 통설을 따랐고 항목마다 따로 대조하지는 않았습니다. 인용하기 전에는 원자료를 확인하세요.'
KEY='<li>□ 시대·문명 묶음</li>'
SAVE=lambda k,h:(os.makedirs('out/'+k,exist_ok=True),open(f'out/{k}/index.html','w').write(nav(h,k).replace('계통도','연대기')))
def render(m,c,raw,js,t):return eval("f'''"+t+"'''",{'m':m,'c':c,'raw':raw,'js':js,'json':json})
KSRC=[["한국민족문화대백과, 고려","https://encykorea.aks.ac.kr/Article/E0003424"],["한국민족문화대백과, 조선","https://encykorea.aks.ac.kr/Article/E0051904"],["한국민족문화대백과, 무신정권","https://encykorea.aks.ac.kr/Article/E0019118"],["한국민족문화대백과, 원간섭기","https://encykorea.aks.ac.kr/Article/E0070275"],["고려 34대 왕의 순서와 재위 기간(국사편찬위원회 자료 정리)","https://www.yugacrew.com/crewletter/goryeo-kings-order-list"],["Wikipedia, 한국사 연표","https://en.wikipedia.org/wiki/Timeline_of_Korean_history"]]
# 한국사
m=meta['korea'];old=json.loads(json.dumps(m))
m['kev']=EV;m['cat']=CAT;m['kings']=[[r['id'],r['name'],r['segs'],r['lab'],r['d']] for r in R]
m['cols']=[['A','B','C'],['D','E','F']];m['open']=['goj','gor','jos'];m['show']='g1'
m['ph']='나라·왕·사건 찾기 (예: 대동법)'
m['lead']+=' 고려 34대와 조선 27대 왕마다 사건 연표를 붙였습니다.'
m['search']='한국사의 나라와 시대가 이어지고 갈라진 관계를 보여 주는 한국어 연대기. 고려 34대와 조선 27대 왕별로 주요 사건을 정리했고, 왕조와 분야를 골라 볼 수 있다. 고조선부터 대한민국까지 담았다. 한국사 연표, 고려 조선 왕조 계보, 왕 순서.'
m['deb']+=[["go1","묘청의 난을 어떻게 볼까","낡은 풍수설로 나라를 어지럽힌 반란이라는 『삼국사기』 편찬자 김부식 쪽의 시각","자주적인 흐름이 유학자들의 사대 흐름에 꺾인 큰 사건이라는 신채호의 평가","개경 세력과 서경 세력의 권력 다툼이라는 면도 함께 봅니다."],["g32","우왕은 공민왕의 아들인가","신돈의 아들이므로 왕이 될 수 없다는 이성계 세력의 주장. 『고려사』도 이를 따라 반역자 열전에 실었습니다.","폐위를 정당화하려고 꾸민 말이라는, 오늘날 유력한 견해","여기서는 공민왕의 아들로 적었습니다."],["k15","광해군은 폭군이었나","인목대비를 가두고 동생을 죽게 한 폭군이라는, 인조반정 세력 이후의 평가","전쟁 복구와 실리 외교에 힘쓴 유능한 왕이라는 20세기 이후의 재평가","외교의 성과와 무리한 궁궐 공사·옥사를 함께 보아야 한다는 견해도 많습니다."],["k22","경종과 정조는 독살되었나","당시의 소문과 정황을 근거로 독살 가능성을 제기하는 견해","남은 의료 기록으로 보면 병으로 죽었을 가능성이 크다는 견해","학계에서는 독살로 단정하지 않습니다. 정조가 반대파 심환지와 주고받은 비밀 편지가 2009년 공개되며 논의가 다시 일었습니다."]]
m['src']+=KSRC+[["국가기록원, 대동법은 어떻게 시행되었을까","https://theme.archives.go.kr/next/sillok/sub3_3.do"],["생글생글, 경신대기근","https://sgsg.hankyung.com/article/2022112539941"],["김동율·정지훈, 경종독살설 연구","https://koreascience.kr/article/JAKO201426059106266.pdf"],["경향신문, 정조 어찰과 독살설","https://www.khan.co.kr/article/200902251432125"]]
js=app()+'''
// 왕조 연표: 왕조와 분야를 골라 본다
const DY={g:['고려',918,1392],k:['조선',1392,1910]};let dy='g',cf='';
const showK=()=>{const [dn,Y0,Y1]=DY[dy],KS=M.kings.filter(k=>k[4]==dy);let n=0,v=0;
E('kt').innerHTML=KS.map(([id,nm,S,lab])=>{const L=EVK[id].filter(e=>!cf||e[2]==cf);n+=L.length;v+=L.filter(e=>e[4]).length;return L.length?`<div class="kr"><div class="kn"><a href="#t-${id}" data-go="${id}">${nm}</a><span>${lab}</span><i class="tr">${S.map(([a,b])=>`<i style="left:${(a-Y0)/(Y1-Y0)*100}%;width:${Math.max((b-a)/(Y1-Y0)*100,.8)}%"></i>`).join('')}</i></div><ol>${L.map(e=>`<li><b>${e[1]}</b><span>${e[3]}${e[4]?'<u title="자료와 대조함">✓</u>':''}</span><em class="c${e[2]}">${M.cat[e[2]]}</em></li>`).join('')}</ol></div>`:''}).join('');
E('kc').textContent=`${dn} 사건 ${n}개 가운데 ${v}개를 자료와 대조했습니다(✓ 표시).`;
document.querySelectorAll('#kd button').forEach(x=>x.setAttribute('aria-pressed',x.dataset.d==dy));document.querySelectorAll('#kf button').forEach(x=>x.setAttribute('aria-pressed',x.dataset.f==cf))};
E('kd').innerHTML=Object.entries(DY).map(([k,d])=>`<button data-d="${k}">${d[0]} ${d[1]}~${d[2]}</button>`).join('');
E('kf').innerHTML=[['','전체'],...Object.entries(M.cat)].map(([k,t])=>`<button data-f="${k}">${t}</button>`).join('');
E('kd').onclick=e=>{const x=e.target.closest('button');if(x){dy=x.dataset.d;showK()}};E('kf').onclick=e=>{const x=e.target.closest('button');if(x){cf=x.dataset.f;showK()}};showK();
'''
c=css(m)+'''.bt{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 12px}.bt button{min-height:44px;padding:8px 16px;border:1px solid var(--sub);border-radius:6px;background:var(--bg);cursor:pointer}.bt button[aria-pressed=true]{background:light-dark(#4a1c28,#f3dfe2);color:light-dark(#fff,#2a0f16);border-color:transparent}#kd button{font-size:18px;font-weight:600;padding:10px 20px}
.kr{display:grid;grid-template-columns:230px minmax(0,1fr);gap:8px 40px;padding:18px 0;border-top:1px solid var(--line)}.kn a{font:700 20px/1.3 Hahmlet,serif;display:block;text-decoration-thickness:1px;text-underline-offset:4px}.kn span{color:var(--sub);font-size:15px}
.tr{display:block;position:relative;height:6px;background:var(--line);margin-top:8px}.tr i{position:absolute;top:0;bottom:0;background:light-dark(#b3264a,#ff9aac)}
.kr ol{list-style:none;margin:0;padding:0}.kr li{display:grid;grid-template-columns:3.4em minmax(0,1fr) auto;gap:0 10px;padding:3px 0;align-items:baseline}.kr li b{font-variant-numeric:tabular-nums}.kr em{font-style:normal;font-size:13px}.cP{color:var(--C)}.cW{color:var(--B)}.cC{color:var(--D)}.cS{color:var(--A)}
@media(max-width:700px){.kr{grid-template-columns:minmax(0,1fr)}}
'''
t=rp(T,KEY,KEY+'<li>◆ 고려·조선의 왕</li>')
t=rp(t,LIM,f'고려·조선의 사건 {len(EV)}개 가운데 {nchk}개는 연도를 아래 자료와 대조해 ✓로 표시했습니다. 표시가 없는 사건과 나머지 설명은 통설을 따른 것이니, 인용하기 전에 원자료를 확인하세요.')
t=rp(t,'<section class="band" id="inf">','''<section class="band" id="dyn"><div class="in"><h2>왕조 연표</h2><p>왕조와 분야를 골라 보세요. 왕 이름을 누르면 위의 나무에서 설명이 열립니다. 막대는 왕조 전체에서 재위한 기간입니다.</p><div class="bt" id="kd" role="group" aria-label="왕조"></div><div class="bt" id="kf" role="group" aria-label="사건 분야"></div><p id="kc" role="status" style="font-size:14px"></p><div id="kt"></div><p style="font-size:14px;margin-top:16px">1895년까지는 음력을 썼기 때문에 연말의 사건과 즉위 연도는 자료에 따라 한 해 차이가 날 수 있습니다. 고종과 순종은 대한제국 황제이지만 관례에 따라 조선 27대에 넣었습니다.</p></div></section>
<section class="band" id="inf">''')
SAVE('korea',render(m,c,'\n'.join(KL)+'\n',js,t))
