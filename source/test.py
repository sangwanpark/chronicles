# 화면 검사: python3 source/test.py  (필요: pip install playwright && playwright install chromium)
import os,subprocess,sys,time
from playwright.sync_api import sync_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PICK={'world':'ott','korea':'bal','religion':'budd','philosophy':'kan','art':'cub'}  # 그림에 있는 항목 하나씩
bad=[]
def ok(c,m):
    if not c:bad.append(m)
s=subprocess.Popen([sys.executable,'-m','http.server','8126','-d',ROOT],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
try:
    with sync_playwright() as p:
        b=p.chromium.launch()
        for d,i in PICK.items():
            for w in(1440,1100,1024,375):
                g=b.new_page(viewport={'width':w,'height':900});er=[];g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.g*/**',lambda r:r.abort())
                g.goto(f'http://localhost:8126/{d}/',wait_until='domcontentloaded');g.wait_for_timeout(300);n=f'{d} {w}px: '
                miss=g.evaluate("[...document.querySelectorAll('[data-go]')].filter(a=>!document.getElementById('t-'+a.dataset.go)).length+[...document.querySelectorAll('a[href^=\"#\"]')].filter(a=>!document.getElementById(a.getAttribute('href').slice(1))).length")
                g.locator(f'#map [data-go={i}]').click();g.wait_for_timeout(600)
                name=g.evaluate("i=>document.querySelector('#t-'+i+' summary b').textContent",i)
                if w>=1100:ok(g.inner_text('#pane h2')==name and g.evaluate('scrollY')==0,n+'오른쪽 설명 창이 바뀌지 않음')
                else:ok(g.locator(f'#t-{i}>details>.d').is_visible(),n+'설명이 펼쳐지지 않음')
                ok(not er,n+f'스크립트 오류 {er}');ok(miss==0,n+f'끊긴 링크 {miss}개');ok(g.evaluate('document.documentElement.scrollWidth')<=w,n+'가로로 넘침');g.close()
        g=b.new_page();g.route('**/fonts.g*/**',lambda r:r.abort())
        for d in PICK:
            g.goto('http://localhost:8126/',wait_until='domcontentloaded');g.click(f'a[href="{d}/"]');g.wait_for_url(f'**/{d}/')
finally:s.terminate()
print('\n'.join(bad) or '모든 검사 통과');sys.exit(bool(bad))
