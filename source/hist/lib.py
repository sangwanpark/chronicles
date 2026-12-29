import json,re
HUB='https://claude.ai/artifact/4Fd27tfKh7TqA36xs5cH8w';U='https://claude.ai/artifact/'
PAGES=[('world','세계사','XGopmLSVnPTSmdcq2Mnf9V'),('korea','한국사','5ZTj3nCtmvdRJKCeQM29kw'),('rel','세계 종교','PG4MNQgRCxAQwMjSCye5o5'),('phil','철학','VHD14TW64zEhpdP9FVAwyN'),('art','미술','QUZJgbqPtQw5zuZ7b8Ea6t')]
def rp(s,a,b,n=1):
    assert s.count(a)==n,(a,s.count(a));return s.replace(a,b)
def nav(html,key):
    a='<header class="band" id="top"><div class="in">'
    html=rp(html,a,a.replace('<div class="in">','<div class="in"><a class="home" href="%s">← 목차로</a>'%HUB) if '\n' not in a else a) if html.count(a)==1 else rp(html,a+'\n',a+'\n')
    foot='<nav class="band more" aria-label="다른 계통도"><div class="in"><a href="%s">← 목차로</a>%s</div></nav>'%(HUB,''.join(f'<a href="{U}{u}">{t}</a>' for k,t,u in PAGES if k!=key))
    html=rp(html,'</main>',foot+'</main>')
    css='<style>.home{display:inline-flex;align-items:center;min-height:44px;margin:-8px 0 12px;padding:0 16px;border:1px solid #ffffff80;border-radius:6px;text-decoration:none;font-weight:600}.home:hover{background:#ffffff22}.more{background:var(--soft);padding-block:20px}.more .in{display:flex;flex-wrap:wrap;gap:4px 24px}.more a{display:inline-flex;align-items:center;min-height:44px;font-weight:600}</style></head>'
    from desk import desk
    return desk(rp(html,'</head>',css),key,PAGES,U,HUB)
CAT={'P':'정치','W':'전쟁·외교','C':'제도·문화','S':'사회·백성'}
YES=['제1차 왕자의 난','제2차 왕자의 난','계유정난','수양대군에게 왕위를 넘김','을사사화','충녕대군','신해통공','진산 사건','신미양요','고종 강제 퇴위','국채보상운동','군대 해산']
NO=['연잉군','삼정이정청']
def kings():
    chk=set(open('checked.txt').read().split());R=[]
    for f,d in(('goryeo.txt','g'),('kings.txt','k')):
        prev=None
        for l in open(f).read().strip().splitlines():
            p=l.split('|')
            if d=='k':p=p[:4]+[p[4]+'-'+p[5]]+p[6:]
            assert len(p)==8,p
            id,par,name,han,segs,who,desc,evs=p
            S=[tuple(map(int,s.split('-'))) for s in segs.split(',')];lo,hi=S[0][0],S[-1][1];E=[];last=0
            for e in evs.split(';'):
                y,c,t=re.match(r'(\d+)([A-Z])(.*)',e).groups();y=int(y)
                assert lo<=y<=hi and y>=last and c in CAT,(id,e);last=y
                ok=t.endswith('*') if d=='g' else ((str(y) in chk or str(y)+c in chk or any(x in t for x in YES)) and not any(x in t for x in NO))
                E.append([id,y,c,t.rstrip('*'),1 if ok else 0])
            lab=', '.join(f'{a}~{b}년' if a!=b else f'{a}년' for a,b in S)
            if id=='g25':lab='1274~1308년(1298년에 잠시 중단)'
            line='|'.join([id,par,'king',name,han,'','','재위 '+lab,'',who,desc,f's:{prev}' if prev else ''])
            R.append(dict(id=id,par=par,d=d,name=name,segs=S,lab=lab,line=line,ev=E));prev=id
    assert [sum(r['d']==x for r in R) for x in'gk']==[34,27];return R
def app():
    js=open('app.js').read()
    js=rp(js,"const next={}","const EVK={};(M.kev||[]).forEach(e=>(EVK[e[0]]??=[]).push(e));\nconst next={}")
    js=rp(js,"['인물',n.who]","[n.kind=='king'?'이름':'인물',n.who]")
    js=rp(js,"['논쟁',d?","['주요 사건',EVK[id]?`<ol class=\"kv\">${EVK[id].map(e=>`<li><b>${e[1]}</b> ${e[3]}${e[4]?'<u title=\"자료와 대조함\">✓</u>':''}</li>`).join('')}</ol>`:''],['논쟁',d?")
    return rp(js,"n.who+' '+n.desc).toLowerCase()","n.who+' '+n.desc+' '+(EVK[n.id]||[]).map(e=>e[1]+' '+e[3]).join(' ')).toLowerCase()")
KCSS='''summary .king b::before{transform:rotate(45deg);background:var(--c)}.d dd:has(.kv){grid-column:1/-1}
.kv{list-style:none;margin:0;padding:0}#tree .kv li{padding:0 0 3px 3.2em;text-indent:-3.2em}#tree .kv li::before,#tree .kv li::after{display:none}.kv b{display:inline-block;width:3.2em;text-indent:0;font-weight:600}
.kv u,.kr u{text-decoration:none;color:var(--D);font-weight:600;margin-left:6px}
'''
def korea_lines():
    R=kings();kl={}
    for r in R:kl.setdefault(r['par'],[]).append(r['line'])
    N={'mus':'mus|gor|tradition|무신정권기|武臣政權|||1170~1270년, 명종~고종||정중부, 최충헌, 만적|무신들이 정변으로 권력을 잡고 왕을 갈아치웠습니다. 농민과 노비의 봉기가 잇따랐고 몽골의 침입에 맞섰습니다. 원종 때 끝났습니다.|s:go1',
    'won':'won|gor|tradition|원 간섭기|元干涉期|||1259~1356년, 원종~충정왕||충선왕, 이제현|몽골이 세운 원의 정치 간섭을 받았습니다. 왕 이름에 충성을 뜻하는 ‘충’을 붙였고 왕의 교체도 원이 좌우했습니다.|p:mus'}
    go1='go1|gor|tradition|고려 전기|高麗前期|||918~1170년, 태조~의종||왕건, 광종, 서희, 강감찬|호족을 누르고 과거제와 지방 제도를 갖추었습니다. 거란의 침입을 막아냈고 귀족 문화가 꽃폈습니다.|'
    go4='go4|gor|tradition|고려 말기|高麗末期|||1351~1392년, 공민왕~공양왕||공민왕, 최영, 이성계, 정몽주|원의 간섭에서 벗어나 개혁을 시도했습니다. 홍건적과 왜구를 막던 무장들이 성장했고 이성계가 새 왕조를 열었습니다.|p:won'
    J={'jo1':'jo1|jos|tradition|조선 전기|朝鮮前期|||1392~1567년, 태조~명종||세종, 성종, 조광조|나라의 제도를 완성하고 과학과 문화를 꽃피웠습니다. 뒤에는 새로 성장한 사림이 여러 차례 사화를 겪었습니다.|',
    'jo2':'jo2|jos|tradition|조선 후기|朝鮮後期|||1674~1863년, 숙종~철종||영조, 정조, 정약용|환국과 탕평을 거치며 상업과 서민 문화가 발달했습니다. 19세기에는 몇몇 가문이 권력을 쥔 세도정치가 이어졌습니다.|s:jo4'}
    jo4='jo4|jos|tradition|조선 중기|朝鮮中期|||1567~1674년, 선조~현종||이황, 이이, 이순신, 송시열|사림이 정치를 이끌며 붕당을 이루었습니다. 임진왜란과 병자호란, 큰 기근을 겪었습니다. 중기를 따로 두지 않고 임진왜란을 기준으로 전기와 후기로만 나누기도 합니다.|s:jo1'
    out=[]
    for l in open('korea.txt').read().strip().splitlines():
        i=l.split('|')[0]
        if i=='mus':out+=[go1]+kl['go1']
        if i=='jo2':out+=[jo4]+kl['jo4']
        l=N.get(i) or J.get(i) or l
        if i=='jos':l=l.replace('이성계, 세종, 영조, 정조|','태조부터 철종까지 25대, 이어 고종|')
        if i=='gor':l=l.replace('왕건, 광종, 공민왕|','태조부터 공양왕까지 34대|')
        if i=='jo3':l=l.replace('1863~1897년|','1863~1897년, 고종|')
        if i=='dae':l=l.replace('1910년 국권을 잃었습니다.','1910년 국권을 잃었습니다. 1897~1907년의 사건은 조선 말기의 고종 항목에 함께 적었습니다.')
        out.append(l)
        if i in kl and i not in('go1','go4','jo4'):out+=kl[i]
        if i=='won':out+=[go4]+kl['go4']
    assert sum('|king|' in l for l in out)==61
    return R,out
