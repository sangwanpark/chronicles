exec(open('all.py').read())
import runpy
s=open('merge.py').read()
s=s.replace("K=open('korea.txt').read().strip().splitlines()","K=KL")
exec(s,globals())
w=json.load(open('meta_w.json'))['world']
w['kev']=EV;w['cols']=[['A','C','F'],['B','D','E']];w['korea']=U+'5ZTj3nCtmvdRJKCeQM29kw'
w['src']+=[s for s in KSRC if s[0] not in{x[0] for x in w['src']}]+[["Wikipedia, 제국 목록","https://en.wikipedia.org/wiki/List_of_empires"]]
raw=open('world_all.txt').read()
ids=[l.split('|')[0] for l in raw.splitlines() if l[0]!='@'];assert len(ids)==len(set(ids))
for l in raw.splitlines():
    if l[0]=='@':continue
    p=l.split('|');assert len(p) in(12,13) and (p[1] in ids or len(p[1])==1),l
    for q in p[11].split(';'):assert not q or q.split(':')[1] in ids,l
t=rp(T,KEY,KEY+'<li>◆ 고려·조선의 왕</li>')
t=rp(t,LIM,'주요 제국 40여 개의 시작과 끝, 고려·조선의 ✓ 표시 사건은 아래 자료와 대조했습니다. 그 밖의 연도와 설명은 통설을 따랐으니 인용하기 전에 원자료를 확인하세요.')
SAVE('world',render(w,css(w),raw,app(),t))
# 철학·미술·종교
os.system('python3 build_c.py')
L2='아래 자료로 일부 항목만 확인했습니다. 그 밖의 연도와 설명은 널리 알려진 통설을 따랐고 항목마다 따로 대조하지는 않았습니다. 인용하기 전에는 원자료를 확인하세요.'
h=rp(open('phil/index.html').read(),L2,'서양 철학자 37명의 생몰 연대와 일부 논쟁은 아래 자료로 확인했습니다. 학파가 활발했던 시기의 경계와 나머지 설명은 통설을 따랐으니 인용하기 전에 원자료를 확인하세요.')
h=rp(h,'"src": [','"src": [["Wikipedia, 서양 철학자 연표", "https://en.wikipedia.org/wiki/Timeline_of_Western_philosophers"], ')
SAVE('phil',h)
SAVE('art',rp(open('art/index.html').read(),L2,'서양 사조의 시기와 일부 논쟁은 아래 자료로 확인했습니다. 사조의 경계는 책마다 몇 년에서 십여 년까지 다릅니다. 나머지 설명은 통설을 따랐으니 인용하기 전에 원자료를 확인하세요.'))
SAVE('rel',open('../religion/index.html').read())
print(len(EV),nchk,len(ids))
