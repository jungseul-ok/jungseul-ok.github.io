from math import sin,exp
from random import Random

def figure(p):
    k=p['fig']
    rng=Random(p['id'])
    b,g,o,n,l='#2363ae','#158475','#d57539','#364456','#b8c6d5'
    a=[]
    def path(d,c=n,w=1.6,f='none',opt=''):
        a.append(f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="{f}" {opt}/>')
    def dot(x,y,c,r=4):
        a.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
    def box(x,y,w,h,c,r=2):
        a.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')
    def label(x,y,t,c=n):
        a.append(f'<text x="{x}" y="{y}" text-anchor="middle" fill="{c}" font-size="10">{t}</text>')
    def arrow(x,y,u,c=n):
        path(f'M{x} {y}H{u}m-5 -4l5 4 -5 4',c)
    if k=='group':
        for x in (0,107):
            for i,j in [(14,42),(23,28),(21,59),(34,46),(49,62),(59,47),(70,36),(66,65),(40,26)]:
                dot(i+x,j,b if i<40 else g,4.3)
            path(f'M{x+50} 12L{x+32 if not x else x+58} 78',n,1.4)
            if not x:
                box(30,31,27,23,'#ffe2cb',9)
                dot(38,41,o);dot(49,45,o)
            label(42+x,93,'Full data' if not x else 'Group removed')
        arrow(86,44,103)
    elif k=='media':
        box(11,11,138,73,'#243349',5)
        for j,c in enumerate([o,'#f6c574','#64beac']):dot(20+7*j,19,c,2)
        a.append('<text x="20" y="39" fill="white" font-family="monospace" font-size="11">$ ffmpeg -i</text>')
        for j in range(40):
            h=2+abs(sin(j*.5)*sin(j*.17))*18
            box(21+j*2,61-h/2,1.4,h,'#7ad3c3')
        box(107,32,77,61,'#cbe2fa',4);dot(164,46,'#f9b85e',8)
        path('M107 76L130 49L158 87H107Z',b,0,b)
        path('M107 84L152 61L184 78V93H107Z',g,0,g)
        box(107,84,77,9,n);box(113,88,64,1,'white');dot(140,88,o,2.8)
    elif k in ['rise','curve']:
        path('M16 8V86H184',l)
        for i,c in enumerate([g,o,b]):
            h=[40,60,76][i] if k=='rise' else rng.randrange(32,78)
            t=[17,45,85][i] if k=='rise' else rng.randrange(16,85)
            path('M'+' '.join(f'{16+x} {84-h*(1-exp(-x/t)):.1f}' for x in range(0,166,3)),c,2.5)
        if p['id']==39:
            path('M116 8V86',n,1.3,'none','class="horizon" stroke-dasharray="3 3"')
            label(116,10,'T')
        else: label(100,99,'Rounds' if k=='rise' else 'Progress')
    elif k in ['prune','graph','tree']:
        layers=[[50],[18,50,82],[10,26,42,58,74,90],[50]] if k=='prune' else [[50],[24,76],[11,37,63,89],[17,33,68,84]] if k=='tree' else [[22,51,79],[12,38,63,89],[22,52,79],[36,68]]
        for j,Y in enumerate(layers[:-1]):
            for i,y in enumerate(Y):
                for z,v in enumerate(layers[j+1]):
                    if k=='graph' and rng.random()>.52 and i!=z:continue
                    if k!='graph' and len(layers[j+1])>1 and i!=z*len(Y)//len(layers[j+1]):continue
                    path(f'M{18+j*53} {y}l53 {v-y}',b if i==z==0 else l,1.4)
        for j,Y in enumerate(layers):
            for i,y in enumerate(Y):dot(18+j*53,y,l if k=='prune' and j==2 and i in [1,2,4] else [n,b,g,o][j],6)
    elif k in ['near','bars']:
        for j in range(2):
            vals=([56,53,20,11] if not j else [53,56,20,11]) if k=='near' else [rng.randrange(11,66) for _ in range(4)]
            for i,h in enumerate(vals):box(14+101*j+i*18,78-h,13,h,[b,o,l,l][i])
            path(f'M{10+j*101} 79h76',n)
            if k=='near':label(48+j*101,93,['A  >  B','B  >  A'][j])
        arrow(88,47,105)
    elif k in ['verify','flow']:
        for i in range(3):
            x=4+i*70
            box(x,22,47,53,['#deebfc','#fff0db','#d4efe9'][i],4)
            for j in range(3):box(x+8,33+j*8,30-j*4,3,[b,o,g][i])
            if i<2:arrow(x+50,47,x+66)
            if k=='verify':label(x+23,90,['Claim','Test','Revise'][i])
        if k=='verify':path('M98 18V8H28V17l-4 -4m4 4 4 -4',o)
    elif k=='map' or k=='grid':
        for i in range(11):
            for j in range(6):
                c=('#dbe9f6' if j<3 else '#a7d7cf') if k=='grid' else '#e6edf3'
                if k=='grid' and (i-5)**2+(j-3)**2<6:c=o
                if k=='map' and (i,j) in [(2,2),(5,2),(5,3),(5,4),(7,1),(8,1)]:c=n
                box(13+i*15,6+j*15,14,14,c)
        if k=='map':
            path('M20 73H65V28H110V58H155V28',b,3);dot(20,73,g,5);dot(155,28,o,6)
    elif k=='wave':
        for i in range(83):
            h=3+abs(sin(.14*i)*sin(.65*i))*rng.randrange(32,88)
            box(13+2*i,50-h/2,1.5,h,g if 30<i<50 else b)
    else:
        for i in range(3):
            for _ in range(22):dot(round(rng.gauss(46+50*i,13)),round(rng.gauss([63,32,64][i],11)),[b,g,o][i],2.7)
    return '<svg aria-hidden="true" viewBox="0 0 195 104" stroke-linejoin="round" stroke-linecap="round">'+''.join(a)+'</svg>'

