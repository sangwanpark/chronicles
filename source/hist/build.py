import re,json,sys,os
css=re.findall(r'<style>(.*?)</style>',open('../religion/index.html').read(),re.S)
meta=json.load(open('meta.json'))
kurl=open('kurl').read().strip() if os.path.exists('kurl') else ''
cols={'korea':[['A','B','C'],['D','E','F']],'world':[['A','C','F'],['B','D','E']]}
for k,m in meta.items():
    raw=open(k+'.txt').read(); m['cols']=cols[k]
    if k=='world': m['korea']=kurl
    ids={l.split('|')[0] for l in raw.splitlines() if l[0]!='@'}
    for l in raw.strip().splitlines():
        if l[0]=='@':continue
        p=l.split('|'); assert len(p) in(12,13),(len(p),l)
        assert p[1] in ids or len(p[1])==1,l
        for q in p[11].split(';'):
            if q: assert q.split(':')[1] in ids,l
        if len(p)==13: assert p[5] and p[6],l
    for d in m['deb']: assert d[0] in ids,d
    c='\n'.join(css).replace('#0d3b45',m['deep']).replace('#3a656d',m['grid'])
    c+='.rl{color:var(--sub);font-size:13px}#pop #ev td{text-align:left}#pop #ev td:first-child{white-space:nowrap;width:9em;color:var(--sub)}\n'
    h=f'''<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8">
<title>{m['title']}</title>
<meta name="claude:search" content="{m['search']}">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hahmlet:wght@600;700&family=IBM+Plex+Sans+KR:wght@400;500;600&display=swap">
<style>{c}</style></head><body>
<header class="band" id="top"><div class="in"><h1>{m['title']}</h1><p>{m['lead']}</p>
<svg id="map" role="group" aria-label="나라와 시대를 시간순으로 그린 계통도"></svg><small>세로 실선은 이어받거나 갈라져 나온 관계, 세로 점선은 정복·교체이거나 같은 지역의 앞 시대입니다. {m['note']}</small></div></header>
<main><section class="band" id="explore"><div class="in"><h2>눌러서 펼쳐보기</h2>
<div class="tools"><input id="q" type="search" placeholder="{m['ph']}" aria-label="찾기"><button id="all">구조 모두 펼치기</button><button id="none">모두 접기</button></div>
<p id="msg" role="status" style="margin:0;font-size:14px"></p>
<ul class="key"><li>● 나라·왕조</li><li>○ 갈라져 나온 나라·정권</li><li>□ 시대·문명 묶음</li><li>나무의 선은 시대와 지역에 따른 묶음입니다. 이어진 관계는 설명의 ‘앞선 흐름’에 있습니다.</li></ul>
<div id="tree"></div></div></section>
<section class="band" id="inf"><div class="in"><h2>나라를 넘어 영향을 준 관계</h2><p>제도와 문화, 사람이 오갔지만 나라가 그대로 이어진 것은 아닌 경우입니다.</p><ul class="flow" id="flow"></ul></div></section>
<section class="band" id="deb"><div class="in"><h2>견해가 갈리는 부분</h2><p>아래 항목은 학자나 나라에 따라 설명이 다릅니다. 이 계통도의 배치도 하나의 정리 방식입니다.</p><div id="debs"></div></div></section>
<section class="band" id="pop"><div class="in"><h2>길이와 전환점</h2><div class="two"><div><h3>얼마나 오래 이어졌나</h3><div id="bars"></div><p>{m['durnote']}</p></div><div><h3>흐름을 바꾼 사건</h3><table><tbody id="ev"></tbody></table></div></div></div></section>
<section class="band" id="src"><div class="in"><h2>출처와 한계</h2><p>견해가 갈리는 항목과 일부 연대는 아래 자료로 확인했습니다. 그 밖의 연도와 설명은 널리 알려진 통설을 따랐고 항목마다 따로 대조하지는 않았습니다. 인용하기 전에는 원자료를 확인하세요.</p><ul id="srcs"></ul></div></section></main>
<script>
{{
const M={json.dumps(m,ensure_ascii=False)};
const RAW=`{raw}`;
{open('app.js').read()}}}
</script></body></html>'''
    os.makedirs(k,exist_ok=True);open(k+'/index.html','w').write(h)
