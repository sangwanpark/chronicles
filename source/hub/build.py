# 편을 더하거나 고칠 때는 P 목록만 바꾼다: 제목, 주소, 설명, 갈래, 바탕색, 최근 수정일
U='https://claude.ai/artifact/'
P=[('세계사','XGopmLSVnPTSmdcq2Mnf9V','여섯 지역의 문명과 나라가 이어지고 갈라진 흐름','서아시아·북아프리카, 유럽, 남·동남아시아, 동아시아(한국사 포함), 중앙유라시아, 아메리카·아프리카·오세아니아','#173a2f','2026-12-30'),
('한국사','5ZTj3nCtmvdRJKCeQM29kw','고조선에서 오늘날의 남과 북까지','첫 나라, 삼국·가야, 남북국, 고려~대한제국(고려 34대·조선 27대 왕별 연표), 식민지와 독립운동, 현대','#4a1c28','2026-12-30'),
('세계 종교','PG4MNQgRCxAQwMjSCye5o5','종교와 종파가 언제, 왜 갈라졌는가','아브라함, 인도, 이란, 동아시아, 한국, 그 밖의 전통','#0d3b45','2026-12-30'),
('철학','VHD14TW64zEhpdP9FVAwyN','누가 누구의 생각을 이어받고 맞섰는가','고대 그리스·로마, 중세와 이슬람, 근대 서양, 현대 서양, 인도와 불교, 중국·한국·일본','#2b2550','2026-12-30'),
('미술','QUZJgbqPtQw5zuZ7b8Ea6t','양식이 어떻게 이어지고 뒤집혔는가','선사·고대, 중세~18세기, 19세기, 20세기 이후, 아시아, 이슬람·아프리카·아메리카·오세아니아','#5a2413','2026-12-30')]
rows=''.join(f'<li style="background:{c}"><a href="{U+u}"><strong>{t}</strong><span class="d"><b>{d}</b><span>{"".join(f"<i>{x}</i>" for x in g.split(", "))}</span></span><time datetime="{w}">{w.replace("-",".")} 수정</time><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6"/></svg></a></li>' for t,u,d,g,c,w in P)
open('index.html','w').write(f'''<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8">
<title>연대기 모음</title>
<meta name="claude:search" content="세계사, 한국사, 세계 종교, 철학, 미술 연대기로 들어가는 한국어 목차 페이지. 짙은 색 가로줄마다 제목과 다루는 갈래, 최근 수정일이 있고, 누르면 해당 연대기가 열린다. 연대기 메인 페이지, 인문 연표 모음, 포털.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hahmlet:wght@700&family=IBM+Plex+Sans+KR:wght@400;600&display=swap">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#fff,#121416);--ink:light-dark(#1b1f22,#eef1f2);--sub:light-dark(#515a60,#aeb7bc)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 "IBM Plex Sans KR","Apple SD Gothic Neo","Malgun Gothic",sans-serif;word-break:keep-all;overflow-wrap:break-word;overflow-x:clip}}
h1,strong{{font-family:Hahmlet,"Nanum Myeongjo",serif;font-weight:700;line-height:1.15}}
header,footer{{padding:clamp(24px,3.6vw,48px) max(5vw,16px)}}h1{{font-size:clamp(34px,5vw,52px);margin:0 0 10px}}p{{margin:0;max-width:62ch}}
ul{{list-style:none;margin:0;padding:0}}
a{{display:grid;grid-template-columns:minmax(150px,240px) minmax(0,1fr) auto 28px;gap:6px 28px;align-items:center;padding:24px max(5vw,16px);min-height:112px;color:#f4f8f8;text-decoration:none}}
strong{{font-size:clamp(28px,3.4vw,38px)}}.d b,.d span{{display:block}}.d b{{font-weight:600;font-size:17px}}.d span{{font-size:15px;color:#ffffffcc}}time{{font-size:14px;color:#ffffffcc;white-space:nowrap}}
svg{{width:28px;height:28px;fill:none;stroke:currentColor;stroke-width:2;transition:transform .15s}}a:hover{{background:#ffffff1c}}a:hover svg{{transform:translateX(5px)}}a:focus-visible{{outline:4px solid #ff7a59;outline-offset:-4px}}
footer{{color:var(--sub);font-size:15px}}
@media(min-width:1100px){{body{{min-height:100vh;display:grid;grid-template-rows:auto 1fr auto}}header{{display:grid;grid-template-columns:auto minmax(0,1fr);gap:48px;align-items:end;padding:36px 3vw 30px}}h1{{margin:0}}main,ul{{display:grid}}ul{{grid-template-columns:repeat(5,minmax(0,1fr))}}li{{display:grid}}a{{grid-template-columns:minmax(0,1fr) 28px;grid-template-rows:auto auto 1fr auto;align-items:start;gap:18px 12px;padding:36px 1.8vw 28px 3vw;min-height:460px}}li+li a{{padding-left:1.8vw}}strong{{grid-column:1/-1;font-size:clamp(38px,3.2vw,58px)}}.d{{grid-column:1/-1;grid-row:2}}.d b{{font-size:19px;line-height:1.45;margin-bottom:16px}}.d span{{font-size:16px}}.d i{{display:block;font-style:normal;padding:7px 0;border-top:1px solid #ffffff2e}}time{{grid-row:4;align-self:center}}svg{{grid-row:4;grid-column:2}}footer{{padding:18px 3vw}}footer p{{max-width:none}}}}
.d i{{font-style:normal}}@media(max-width:1099px){{.d i+i::before{{content:", "}}}}
@media(max-width:760px){{a{{grid-template-columns:minmax(0,1fr) 28px}}.d,time{{grid-column:1}}svg{{grid-column:2;grid-row:1}}}}
@media(prefers-reduced-motion:reduce){{svg{{transition:none}}}}
</style></head><body>
<header><h1>연대기 모음</h1><p>나라, 종교, 생각, 그림이 어떻게 이어지고 갈라졌는지 정리한 목차입니다. 제목을 누르면 해당 연대기가 열립니다.</p></header>
<main><ul>{rows}</ul></main>
<footer><p>자료와 대조한 범위는 편마다 다르며 나머지는 통설을 따랐습니다. 각 연대기 끝에 출처와 한계를 적었습니다.</p></footer></body></html>''')
