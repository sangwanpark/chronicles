import json,re
t=open('meta_c.json').read().replace('.replace("","")','')
meta=json.loads(t)
meta['phil']['deb']=[["pre","철학은 그리스에서 시작됐나","신화에서 벗어난 체계적 물음은 그리스에서 시작했다는 전통적 견해","인도와 중국에서도 비슷한 시기에 따로 생겼다는 견해","공통 뿌리를 두지 않고 나란히 놓았습니다."],["con","동양 사상도 철학인가","종교나 처세의 가르침에 가깝고 서양식 논증이 약하다는 견해","논증과 형이상학을 갖추었으며 좁은 정의가 문제라는 견해","‘철학’이라는 말은 19세기 일본에서 만든 번역어입니다. 여기서는 모두 철학으로 다루었습니다."],["soc","진짜 소크라테스는 어떤 사람이었나","플라톤의 초기 대화편이 실제 모습에 가깝다는 견해","남은 기록이 서로 달라 실제 모습을 알기 어렵다는 견해","학계에서는 ‘소크라테스 문제’라고 부릅니다."],["rat","합리론과 경험론은 정말 맞섰나","대륙의 합리론과 영국의 경험론이 대립했다는 교과서식 구분","칸트 이후에 정리된 틀이며 실제로는 겹치는 점이 많다는 견해","널리 쓰는 구분이라 따랐지만 지나친 단순화일 수 있습니다."],["ana","분석철학과 대륙철학은 왜 갈라졌나","프레게와 후설 이후 방법과 문제의식이 달라졌다는 견해","글쓰기 방식과 학교 제도의 차이일 뿐 뚜렷한 경계는 없다는 견해","프레게와 후설은 서로의 글을 읽고 비판한 사이였습니다."],["dao","노자는 실제 인물인가","공자와 같은 시대의 인물이라는 전승","여러 사람의 글이 모인 책이 『도덕경』이라는 학계의 유력한 견해","가장 오래된 필사본은 기원전 4세기 말 무렵의 것입니다."],["sil","실학은 하나의 학파였나","성리학에 맞선 근대적 개혁 사상이라는 견해","당사자들은 유학자였고 20세기에 묶은 이름이라는 견해","개혁의 성격과 뒤에 붙은 이름이라는 점을 함께 적었습니다."],["phe","하이데거의 나치 협력을 어떻게 볼까","철학과 정치적 행동은 나누어 평가할 수 있다는 견해","그의 철학 안에도 문제가 스며 있다는 견해","2014년부터 공개된 『검은 노트』의 반유대주의 서술로 논쟁이 커졌습니다."]]
css=re.findall(r'<style>(.*?)</style>',open('../religion/index.html').read(),re.S)
js=open('app.js').read()
def rp(a,b):
    global js
    assert js.count(a)==1,a;js=js.replace(a,b)
rp("const REL={s:'이어받음·갈라져 나옴',r:'이름·체제를 바꿈',p:'정복·교체 또는 같은 지역의 앞 시대'};","const REL=M.rel;")
rp("['한자·영어',n.or]","[M.orl,n.or]")
rp('y+=R;at[n.id]=y;','if(M.sub?.[n.id])y+=20;y+=R;at[n.id]=y;')
rp('x="2" y="${y+4}">${M.sub','x="2" y="${y-17}">${M.sub')
i=js.index("const D=M.dur");j=js.index("E('ev').innerHTML")
js=js[:i]+"E('rows').innerHTML=M.rows.map(r=>`<tr><td>${r[0]}</td><td>${r[1]}</td></tr>`).join('');\n"+js[j:]
for k,m in meta.items():
    raw=open(k+'.txt').read()
    ids={l.split('|')[0] for l in raw.splitlines() if l[0]!='@'}
    n=[l for l in raw.splitlines() if l[0]!='@'];assert len(ids)==len(n)
    for l in n:
        p=l.split('|');assert len(p) in(12,13),(len(p),l);assert p[1] in ids or len(p[1])==1,l
        for q in p[11].split(';'):
            if q:assert q[:2] in('s:','p:') and q[2:] in ids,l
        if len(p)==13:assert p[5] and p[6],l
    for d in m['deb']:assert d[0] in ids,d
    for a,b,_ in m['inf']:assert a in ids and b in ids,(a,b)
    for x in m['open']+[m['show']]+list(m['sub']):assert x in ids,x
    c='\n'.join(css).replace('#0d3b45',m['deep']).replace('#3a656d',m['grid'])
    c+='.rl{color:var(--sub);font-size:13px}#pop td{text-align:left}#pop td:first-child{width:9.5em;color:var(--sub)}\n'
    h=f'''<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8">
<title>{m['title']}</title>
<meta name="claude:search" content="{m['search']}">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hahmlet:wght@600;700&family=IBM+Plex+Sans+KR:wght@400;500;600&display=swap">
<style>{c}</style></head><body>
<header class="band" id="top"><div class="in"><h1>{m['title']}</h1><p>{m['lead']}</p>
<svg id="map" role="group" aria-label="학파와 사조를 시간순으로 그린 계통도"></svg><small>세로 실선은 이어받은 관계, 세로 점선은 앞 흐름에 맞서며 나온 관계입니다. {m['note']}</small></div></header>
<main><section class="band" id="explore"><div class="in"><h2>눌러서 펼쳐보기</h2>
<div class="tools"><input id="q" type="search" placeholder="{m['ph']}" aria-label="찾기"><button id="all">구조 모두 펼치기</button><button id="none">모두 접기</button></div>
<p id="msg" role="status" style="margin:0;font-size:14px"></p>
<ul class="key">{''.join('<li>'+x+'</li>' for x in m['key'])}<li>나무의 선은 시대와 지역에 따른 묶음입니다. 이어받거나 맞선 관계는 설명의 ‘앞선 흐름’에 있습니다.</li></ul>
<div id="tree"></div></div></section>
<section class="band" id="inf"><div class="in"><h2>{m['infh']}</h2><p>{m['infp']}</p><ul class="flow" id="flow"></ul></div></section>
<section class="band" id="deb"><div class="in"><h2>견해가 갈리는 부분</h2><p>아래 항목은 학자에 따라 설명이 다릅니다. 이 계통도의 배치도 하나의 정리 방식입니다.</p><div id="debs"></div></div></section>
<section class="band" id="pop"><div class="in"><div class="two"><div><h2>{m['left']}</h2><table><tbody id="rows"></tbody></table></div><div><h2>흐름을 바꾼 순간</h2><table><tbody id="ev"></tbody></table></div></div></div></section>
<section class="band" id="src"><div class="in"><h2>출처와 한계</h2><p>아래 자료로 일부 항목만 확인했습니다. 그 밖의 연도와 설명은 널리 알려진 통설을 따랐고 항목마다 따로 대조하지는 않았습니다. 인용하기 전에는 원자료를 확인하세요.</p><ul id="srcs"></ul></div></section></main>
<script>
{{
const M={json.dumps(m,ensure_ascii=False)};
const RAW=`{raw}`;
{js}}}
</script></body></html>'''
    import os;os.makedirs(k,exist_ok=True);open(k+'/index.html','w').write(h)
