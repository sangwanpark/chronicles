import json
W=open('world.txt').read().strip().splitlines();K=open('korea.txt').read().strip().splitlines()
chart='goj buy gog bae sil gay uni bal gor jos dae ilj imj rok prk'.split()
extra={'nak':';p:han','lia':';p:bal'}
def fix(l):
    p=l.split('|');p+=['']*(13-len(p))
    if p[1] in 'ABCDEF':p[1]='kor'
    p[12]='c' if p[0] in chart else ''
    if p[0] in extra:p[11]+=extra[p[0]]
    return '|'.join(p) if p[12] else '|'.join(p[:12])
ko=[fix(l) for l in K if l[0]!='@']
wid={l.split('|')[0] for l in W if l[0]!='@'};assert not wid&{l.split('|')[0] for l in ko}
out=[]
for l in W:
    if l.startswith('kor|'):continue
    if l.startswith('lia|'):l=l.replace('p:trk','p:trk;p:bal')
    if l.startswith('d2|'):
        out.append('kor|D|tradition|한국|Korea|||선사 시대~현재|한반도·만주||고조선에서 삼국, 남북국, 고려, 조선을 거쳐 오늘날의 대한민국과 북한으로 이어집니다.|');out+=ko
    out.append(l)
open('world_all.txt','w').write('\n'.join(out)+'\n')
m=json.load(open('meta.json'));w,k=m['world'],m['korea']
w['lead']='한국사를 포함해 여섯 지역의 문명과 나라가 어떻게 이어지고 갈라졌는지 보여 줍니다. 이름을 누르면 아래에서 설명이 펼쳐집니다.'
w['search']='한국사를 포함한 세계 주요 문명과 나라의 이어짐과 갈라짐을 보여 주는 한국어 계통도. 시간순 그림에서 나라를 누르면 아래 나무에서 설명이 펼쳐진다. 여섯 지역, 영향 관계, 학계 논쟁을 담았다. 세계사 연표, 한국사 연표, 제국 계보, world history family tree.'
w['ph']='나라·문명·인물 찾기 (예: 고려)'
w['note']+=' 삼국과 가야는 『삼국사기』 등 옛 기록의 연도에 두었습니다.'
w['sub']={'xia':'중국','goj':'한국','yam':'일본'}
w['open']=['a1','b1','d1','kor']
w['inf']=[x for x in w['inf'] if x[1]!='kor']+[['han','gog','한자·유교·율령이 들어왔고 불교도 중국을 거쳐 전해졌습니다. 백제·신라에도 이어졌습니다.'],['tan','uni','제도와 유학, 불교문화를 받아들여 자기 방식으로 바꾸었습니다.'],['tan','bal','3성 6부제 등을 받아들이되 이름과 운영은 독자적으로 했습니다.'],['bae','yam','불교와 건축, 여러 기술을 전했습니다.'],['gay','yam','철과 토기 기술이 건너갔습니다.'],['yua','gor','정치 간섭과 함께 옷차림·음식·말에도 흔적을 남겼습니다.'],['jos','edo','임진왜란 때 끌려간 도공과 이후 통신사가 도자기와 학문에 영향을 주었습니다.'],['mei','ilj','일본 제국이 대한제국의 국권을 빼앗아 식민지로 지배했습니다.']]
w['deb']+=k['deb']
w['dur']+=['sil+uni','gog','gor','jos'];w['durname']=k['durname']
w['durnote']+=' 신라와 고구려는 『삼국사기』의 건국 연도로 계산했습니다.'
ev={'기원전 108','676','936','1446','1592','1919','1950'}
yr=lambda e:-int(e[0].split()[1].strip('경')) if '기원전' in e[0] else int(e[0])
w['ev'][0][0]='기원전 3200'
w['ev']=sorted(w['ev']+[[e[0],'한국: '+e[1]] for e in k['ev'] if e[0] in ev],key=yr)
w['ev'][0][0]='기원전 약 3200'
w['src']+=k['src']
json.dump({'world':w},open('meta_w.json','w'),ensure_ascii=False)
