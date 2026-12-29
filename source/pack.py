# 깃허브 배포용: 클로드 아티팩트 주소를 상대 주소로 바꿔 저장소 맨 위 폴더에 쓴다
import re,os
A='https://claude.ai/artifact/'
D={'XGopmLSVnPTSmdcq2Mnf9V':'world','5ZTj3nCtmvdRJKCeQM29kw':'korea','PG4MNQgRCxAQwMjSCye5o5':'religion','VHD14TW64zEhpdP9FVAwyN':'philosophy','QUZJgbqPtQw5zuZ7b8Ea6t':'art'}
S={'world':'world','korea':'korea','rel':'religion','phil':'philosophy','art':'art'}
def conv(h,up):
    h=h.replace(A+'4Fd27tfKh7TqA36xs5cH8w',up or './')
    for k,v in D.items():h=h.replace(A+k,up+v+'/')
    assert 'claude.ai' not in h
    d=re.search(r'<meta name="claude:search" content="([^"]*)">',h)
    return h.replace(d[0],f'<meta name="description" content="{d[1]}">')
for k,v in S.items():
    os.makedirs('../'+v,exist_ok=True);open(f'../{v}/index.html','w').write(conv(open(f'hist/out/{k}/index.html').read(),'../'))
open('../index.html','w').write(conv(open('hub/index.html').read(),''))
