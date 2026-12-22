import sys,time
from iles import *
import lib
R=np
PAL['sol3']=dict(r1='#6d6a86',r2='#a79aa6',h1='#4f8a5a',h2='#74a35c',h3='#a9b468',s1='#ead2a8',s2='#d3b288',t1='#e2cfae',t2='#c9b08c',z0=.45)
PAL['sol4']=dict(r1='#5f6288',r2='#a596a8',h1='#4b8560',h2='#6f9f60',h3='#a5ae68',s1='#ead2a8',s2='#d3b288',t1='#e2cfae',t2='#c9b08c',z0=.45)
PAL['sol5']=dict(r1='#7a6a68',r2='#b99a82',h1='#4f8f68',h2='#79a95f',h3='#b3b768',s1='#f0d9ad',s2='#dcbb8c',t1='#d9c3a0',t2='#bfa582',z0=.45)
BL='#e9e2d6';BO='#5b7cff'
def voie(L,l=.3):
    def f(x,z):
        m=0*np.asarray(x,float)
        for a,b,c,e in L: D=math.dist((a,b),(c,e));q=np.clip(((x-a)*(c-a)+(z-b)*(e-b))/D**2,0,1);m=np.maximum(m,1-liss(l,l+.25,np.hypot(x-a-q*(c-a),z-b-q*(e-b))))
        return m
    return f
def arc(w,h,n=8): return [(-w,0),(-w,h)]+[(w*math.cos(pi-pi*i/n),h+w*math.sin(pi*i/n)) for i in range(1,n)]+[(w,h),(w,0)]
def baie(I,M,w,h,em=2.2):
    I.add(ext([(a*1.35,b*1.06) for a,b in arc(w,h)],.05),'pierre','#d9cdb8',M);I.add(ext(arc(w,h),.04),'uni','#ffbf66',M@Tr(0,-.02,.02),em=em)
    for q in(-w*.33,w*.33): I.add(box(.018,.02,h+w*.8),'metal','#3b4260',M@Tr(q,-.05,.02))
    for q in(.35,.7): I.add(box(w*2,.02,.018),'metal','#3b4260',M@Tr(0,-.05,h*q+.05))
def dome(I,x,y,z,r,c='#3f6f9a',lan=True):
    M=Tr(x,y,z);I.add(cyl(r,r,r*.7,28),'bloc',BL,M);I.add(cyl(r*1.1,r*1.1,.07,28,r*.7),'pierre',BL,M)
    for k in range(12): a=k/12*TAU;baie(I,M@Tr(r*math.cos(a),r*math.sin(a),r*.1,rz=a+pi/2),r*.1,r*.33)
    I.add(lathe([(r*1.02*math.cos(t),r*.7+.07+r*.95*math.sin(t)) for t in np.linspace(0,pi/2-.05,12)],32,False),'metal',c,M,sm=True)
    for k in range(12): a=k/12*TAU;I.add(tube([(r*1.03*math.cos(t)*math.cos(a),r*1.03*math.cos(t)*math.sin(a),r*.7+.07+r*.96*math.sin(t)) for t in np.linspace(0,1.45,8)],.018,4),'metal','#e0b050',M)
    if lan: zt=r*1.65+.05;I.add(cyl(.13*r+.05,.13*r+.05,.24,10,zt),'uni','#ffd070',M,em=4);I.add(lathe([(.2*r+.05,zt+.24),(.05,zt+.42),(.012,zt+.75)],10),'metal','#e0b050',M);I.lampe(x,y,z+zt+.5,'#ffc060',6)
def livre(I,x,y,z,rz,s=.1):
    for u in(-1,1): I.add(grille(lambda a,b:(u*a*s,(b-.5)*s*1.3,s*.35*math.sin(a*pi*.8)*(1)+.01),5,1),'uni','#fff6e2',Tr(x,y,z,rz=rz),em=.12,vers=(0,0,1))
CC=['#5b7cff','#f0b23a','#e9efff','#d9563f','#2f9f94','#7a5cc0','#33406e']
def eleve(I,q,rz,p='debout',s=1.05): I and gens(I,*q,rz,CC[rnd.randrange(7)],['#2b3354','#4a5578','#6b5a4a'][rnd.randrange(3)],p,s,robe=False)
def bibliotheque(I,x,y,z):
    M=Tr(x,y,z);A=lambda g,k,c,m=None,**q:I.add(g,k,c,M if m is None else M@m,**q)
    for k in range(5): A(box(5.7-.16*k,3.3-.24*k,.09,.09*k-.35),'bloc',BL,Tr(0,-.05*k+.1,0))
    b=.1;A(box(5.0,1.9,1.55,b-.3),'bloc',BL,Tr(0,.35,0));A(box(5.2,2.1,.12,b+1.25),'pierre',BL,Tr(0,.35,0));A(box(4.9,1.8,.16,b+1.36),'bloc','#d8d0c4',Tr(0,.35,0))
    for u in(-1,1):
        for q in(1.32,1.78,2.24): baie(I,M@Tr(u*q,-.62,b+.12),.14,.72)
        for q in(-.2,.4,1.0): baie(I,M@Tr(u*2.51,q,b+.12,rz=u*pi/2),.14,.72)
    A(box(2.3,1.1,1.5,b),'bloc',BL,Tr(0,-.2,0));A(ext(arc(.24,.7),.05),'uni','#ffb850',Tr(0,-.77,b),em=2.6)
    for q in(-.72,.72): baie(I,M@Tr(q,-.76,b+.12),.12,.7)
    for q in np.linspace(-1.05,1.05,6): colonne(I,x+q,y-1.12,z+b-.02,1.5,BL,r=.085)
    A(box(2.55,.95,.17,b+1.48),'pierre',BL,Tr(0,-.85,0));A(ext([(-1.32,0),(1.32,0),(0,.55)],.9),'pierre',BL,Tr(0,-.86,b+1.65));A(ext([(-.98,.08),(.98,.08),(0,.44)],.02),'uni','#39508f',Tr(0,-1.32,b+1.65))
    A(ext([(-.16,.0),(-.05,-.1),(.2,.16),(.14,.2),(-.05,.0),(-.11,.05)],.05),'uni','#ffc94e',Tr(0,-1.34,b+1.86),em=2.5)
    dome(I,x,y+.45,z+b+1.5,.78);I.lampe(x,y-1.9,z+1.0,'#ffb860',26,.3)
    for u in(-1,1): I.lampe(x+u*1.8,y-1.3,z+.9,'#ffb860',9,.2)
def tableau(I,x,y,z):
    M=Tr(x,y,z);A=lambda g,k,c,m=None,**q:I.add(g,k,c,M if m is None else M@m,**q);[A(box(.09,.09,.5,-.1),'metal','#39415f',Tr(u*.8,0,0)) for u in(-1,1)];A(box(2.15,.1,1.3,.32),'metal','#2b3354');A(box(2.0,.02,1.16,.39),'uni','#1b2f6e',Tr(0,-.06,0),em=.9)
    for k,h in enumerate((.25,.42,.36,.6,.78)): A(box(.11,.02,h,.5),'uni',['#8fa8ff','#8fa8ff','#8fa8ff','#8fa8ff','#ffc94e'][k],Tr(-.75+.17*k,-.08,0),em=2.4)
    for k in range(3): A(box(.42,.02,.05,.68+.27*k),'uni','#cfdcff',Tr(.6,-.08,0),em=1.8);A(ext([(-.08,.0),(-.03,-.06),(.09,.08),(.06,.1),(-.03,.0),(-.06,.03)],.02),'uni','#5fe0a8',Tr(.24,-.08,.7+.27*k),em=2.6)
    I.lampe(x,y-.6,z+.95,'#7f9cff',14,.4)
def table(I,x,y,z,rz,n=2):
    M=Tr(x,y,z,rz=rz);I.add(box(1.0,.34,.05,.3),'planche','#a87748',M);[I.add(box(.05,.28,.3),'bois','#6b4530',M@Tr(u*.42,0,0)) for u in(-1,1)];[I.add(box(1.0,.13,.04,.11),'planche','#8a5f3c',M@Tr(0,v*.34,0)) for v in(-1,1)]
    for u in(-.27,.27):
        for v in(-1,1):
            q=app(M,[(u,v*.32,0)])[0]
            if rnd.random()<.8: eleve(I,q,rz+(pi if v<0 else 0),'assis')
            w=app(M,[(u,v*.08,.355)])[0];livre(I,*w,rz,.075)
    I.add(cyl(.012,.012,.2,6,.35),'metal','#c9973f',M);I.add(cyl(.07,.035,.07,10,.52),'uni','#ffd070',M,em=5);p=app(M,[(0,-.05,.66)])[0];I.lampe(*p,'#ffc060',2.2,.05)
def decor(I,H,ray,arb,tc,ok,quai,n=(60,360,34),roc='#8f8796'):
    for x,z,y in seme(H,ray*.88,n[0],lambda x,z,y,p:.6<y<5.5 and p<1.4 and ok(x,z),.55): arb(I,x,-z,y)
    for x,z,y in seme(H,ray*.9,n[1],lambda x,z,y,p:.5<y<5 and p<.9 and ok(x,z),.13,6): touffe(I,x,-z,y,.12+rnd.random()*.1,tc[rnd.randrange(len(tc))],4)
    for x,z,y in seme(H,ray*.8,26,lambda x,z,y,p:.6<y<4 and p<.8 and ok(x,z),.5,7): buisson(I,x,-z,y,.13+rnd.random()*.14,tc[0],3)
    for x,z,y in seme(H,ray*.8,30,lambda x,z,y,p:.6<y<3 and p<.8 and ok(x,z),.5,11): fleurs(I,x,-z,y,['#8fa8ff','#ffe08a','#fff4e0','#c9a8ff'][rnd.randrange(4)])
    for x,z,y in seme(H,ray*1.02,n[2],lambda x,z,y,p:-.3<y<.4 and quai(x,z),.75,9): rocher(I,x,-z,y+.02,.18+rnd.random()**2*.6,roc)
SA=lambda I,x,y,z:sapin(I,x,y,z,1.1+rnd.random()*.9,['#3a6f58','#477c50','#316152','#5a8a55'][rnd.randrange(4)])
# ===== A. ScoreUp, le campus =====
def campus(I):
    ray=9.5
    def H(x,z):
        x=np.asarray(x,float);z=np.asarray(z,float);d=cote(3,ray,x,z);p=1-liss(.55,1,d);r=np.hypot(x*.92,z-.9);pl=1-liss(4.4,6.2,r);m=(crete(x*.2+13,z*.2+2)*4.6+4.2*np.exp(-((x+1.6)**2/7+(z+5.6)**2/3.2))+2.6*np.exp(-((x-3.4)**2/4+(z+5.0)**2/3)))*liss(.4,-3.4,z)*p**.5;h=p*(1.1+fbm(x*.35,z*.35)*.5)+m;return fini(mix(h,1.35+.25*(z<-9),pl*p**.3),d)
    V=[(0,.6,0,7.4),(0,2.6,-3.1,3.0),(0,2.6,3.2,3.0),(-3.1,.4,3.1,.4)];ch0=voie(V,.3);ch=lambda x,z:np.maximum(ch0(x,z),(1-liss(1.0,1.35,np.hypot(x,z-2.6))));S=terrain(3,H,ray,ch);P=lambda x,z,dy=0:(x,-z,float(H(x,z))+dy)
    bibliotheque(I,*P(0,-1.35,.3))
    # place centrale : le livre de pierre
    q=P(0,2.6);I.add(cyl(.72,.66,.16,28,-.04),'bloc',BL,Tr(*q));I.add(cyl(.42,.36,.3,20,.1),'pierre',BL,Tr(*q))
    for u in(-1,1): I.add(grille(lambda a,b:(u*a*.62,(b-.5)*.8,.5+.24*math.sin(a*pi*.75)+.12*a-(b-.5)*-.28),10,2),'uni','#fff3d8',Tr(*q),em=.55,vers=(0,0,1));[I.add(box(.38,.02,.012),'uni',BO,Tr(q[0]+u*.33,q[1]-.24+.12*k,q[2]+.76+.035*k,rx=.27,ry=-u*.12),em=1.4) for k in range(5)]
    I.lampe(q[0],q[1]-.2,q[2]+1.35,'#ffe0a0',8,.2)
    # cours en plein air
    cx,cz=-3.55,2.2;tableau(I,*P(cx,cz-.95))
    for k in range(3):
        r=1.05+.5*k;c=P(cx,cz-.6);I.add(lathe([(r-.1,-.1),(r-.1,.13),(r+.12,.13),(r+.12,-.1)],30,False,pi+.45,TAU-.45),'bloc','#d8cdbb',Tr(*c))
        for j in range(4+k):
            if rnd.random()<.86: a=pi+.65+(pi-1.3)*j/(3+k);eleve(I,(c[0]+r*math.cos(a),c[1]+r*math.sin(a),c[2]),a-pi/2+pi,'assis')
    eleve(I,P(cx+.95,cz-.55),-.6,'accuse',1.12)
    for x,z,r in((2.7,1.75,.15),(4.0,2.3,-.35),(2.9,3.6,.3),(4.15,3.75,-.1)): table(I,*P(x,z),r)
    for z in(4.1,5.0,5.9): [lanterne(I,*P(u*.62,z),1.0,'#ffc468',4) for u in(-1,1)]
    for x,z in((-1.5,1.3),(1.5,1.3),(-1.35,3.5),(1.35,3.5),(-5.2,3.3),(5.1,2.8)): lanterne(I,*P(x,z),1.0,'#ffc468',4)
    for x,z in((-3.05,-.3),(3.05,-.3),(-3.3,-1.3),(3.3,-1.3),(-1.0,4.5),(1.0,4.5),(-1.05,5.4),(1.05,5.4)): cypres(I,*P(x,z),1.5+rnd.random()*.3)
    for x,z,r,p in((-.35,.9,.3,'debout'),(.1,1.0,-.4,'debout'),(.9,1.9,1.2,'fete'),(-.95,2.2,-1.,'debout'),(.35,3.9,.1,'debout'),(-.2,4.7,3.1,'debout'),(.15,4.75,3.,'debout'),(-1.6,2.7,1.4,'debout'),(1.9,2.6,-1.5,'debout'),(.3,6.1,3.1,'debout'),(1.2,.3,.6,'debout'),(-.9,3.1,2.4,'accuse')): eleve(I,P(x,z),r,p)
    ponton(I,0,-6.9,.36,0,2.6);pirogue(I,1.3,-8.6,-.04,1.3,c=('#33406e','#f0b23a','#5b7cff'));drapeau(I,*P(-1.6,-5.6),.9,'#f0b23a')
    decor(I,H,ray,SA,['#6f9f5a','#8ab05e','#5a8f5a'],lambda x,z:(z<-2.6 or abs(x)>5.3 and z<3.2) and not(abs(x)<3.4 and z>-3.2 and z<4.2) and not(math.hypot(x+3.5,z-2.3)<2.4) and not(math.hypot(x-3.5,z-2.8)<2.0),lambda x,z:not(abs(x)<1.3 and z>4),(74,380,36));return S,H
# ===== B. ScoreUp, l'ascension =====
def ascension(I):
    ray=9;E=[(.2,6.4,.75),(-3.0,4.5,1.45),(2.9,3.2,2.55),(-2.4,1.5,3.85),(1.9,.1,5.2),(-.2,-1.5,6.5)]
    def H(x,z):
        x=np.asarray(x,float);z=np.asarray(z,float);d=cote(4,ray,x,z);p=1-liss(.5,1,d);r=np.hypot(x*.95,(z+1.5)*.92);h=p*(.9+fbm(x*.4,z*.4)*.6)+6.0*np.clip(1-r/6.6,0,1)**1.05+crete(x*.28+4,z*.28+8)*1.5*liss(6.5,2.5,r)*liss(.8,2,r)
        B=np.full(x.shape,9.);Y=np.zeros(x.shape)
        for (a,b,ya),(c,e,yc) in zip(E,E[1:]): D=math.dist((a,b),(c,e));q=np.clip(((x-a)*(c-a)+(z-b)*(e-b))/D**2,0,1);k=np.hypot(x-a-q*(c-a),z-b-q*(e-b));Y=np.where(k<B,mix(ya,yc,liss(.14,.86,q)*.0+np.clip((q-.14)/.72,0,1)),Y);B=np.minimum(B,k)
        h=mix(h,Y-.05,1-liss(.42,1.0,B))
        for i,(a,b,y) in enumerate(E): rr=1.75 if i==5 else .95;k=np.hypot(x-a,z-b);h=mix(h,y,1-liss(rr,rr+.5,k))
        return fini(h,d)+.25
    S=terrain(4,H,ray,lambda x,z:np.maximum.reduce([(1-liss(.8,1.05,np.hypot(x-a,z-b))) for a,b,_ in E]));P=lambda x,z,dy=0:(x,-z,float(H(x,z))+dy)
    for (a,b,ya),(c,e,yc) in zip(E,E[1:]):
        D=math.dist((a,b),(c,e));n=int(D/.17);rz=math.atan2(-(e-b),c-a)
        for k in range(n):
            t=(k+.5)/n;s=np.clip((t-.14)/.72,0,1);x,z=mix(a,c,t),mix(b,e,t);I.add(box(.19,.86,.6),'bloc',BL,Tr(x,-z,mix(ya,yc,s)-.55,rz=rz))
            if k%5==2: [ (I.add(cyl(.035,.03,.34,8),'metal','#39415f',Tr(*app(Tr(x,-z,mix(ya,yc,s),rz=rz),[(0,u*.42,0)])[0])),I.add(sph(.06,8,6),'uni','#ffc968',Tr(*app(Tr(x,-z,mix(ya,yc,s)+.38,rz=rz),[(0,u*.42,0)])[0]),em=5)) for u in(-1,1)];I.lampe(x,-z-.1,mix(ya,yc,s)+.6,'#ffc060',4,.1)
    # cinq paliers, cinq portes
    for i,(a,b,y) in enumerate(E[:5]):
        I.add(cyl(1.0,.98,.12,40,y-.1),'bloc',BL,Tr(a,-b,0));I.add(cyl(.8,.8,.03,40,y+.01),'pierre','#cfc4b2',Tr(a,-b,0));M=Tr(a,-b+.35,y,s=1.05);w=.42;c='#8fa8ff' if i<4 else '#ffc94e'
        Q=arc(w,.85,12);I.add(ext([(-w-.2,0),(-w-.2,1.0)]+[((w+.2)*math.cos(pi-pi*k/12),1.0+(w+.12)*math.sin(pi*k/12)) for k in range(1,12)]+[(w+.2,1.0),(w+.2,0)]+Q[::-1],.26),'bloc',BL,M);I.add(tube([(u,-.14,v) for u,v in Q],.03,6),'uni',c,M,em=5);I.add(ext(arc(w,.85,12),.01),'uni',hx(c)*.35,M@Tr(0,.05,0),em=.9);I.add(sph(.09,10,8),'uni',c,M@Tr(0,-.1,1.68),em=5);I.lampe(a,-b-.45,y+.8,c,10,.2)
        for r,p in((.5,'debout'),(2.4,'fete')) if i in(1,3) else ((-.6,'debout'),): eleve(I,(a+.62*math.sin(r),-b-.35-.25*abs(math.cos(r)),y+.04),r,p,1.15)
    a,b,y=E[5];I.add(cyl(1.75,1.7,.2,48,y-.12),'bloc',BL,Tr(a,-b,0));I.add(cyl(1.15,1.1,1.15,32,y),'bloc',BL,Tr(a,-b,0));I.add(cyl(1.27,1.27,.1,32,y+1.12),'pierre',BL,Tr(a,-b,0));[baie(I,Tr(a+1.13*math.cos(q),-b+1.13*math.sin(q),y+.15,rz=q+pi/2),.15,.5) for q in np.arange(12)/12*TAU];r=1.1
    I.add(lathe([(r*math.cos(t),y+1.2+r*.95*math.sin(t)) for t in np.linspace(0,pi/2-.02,14)],40,False),'metal','#4a74b8',Tr(a,-b,0),sm=True);[I.add(tube([(1.01*r*math.cos(t)*math.cos(q),1.01*r*math.cos(t)*math.sin(q),y+1.2+r*.96*math.sin(t)) for t in np.linspace(0,1.5,9)],.02,4),'metal','#e0b050',Tr(a,-b,0)) for q in np.arange(14)/14*TAU]
    I.add(tube([(a+.1,-b-.5,y+1.75),(a+.55,-b-1.35,y+2.6)],[.2,.26],16),'metal','#d9dde8',sm=True);I.add(tube([(a+.545,-b-1.34,y+2.59),(a+.56,-b-1.37,y+2.62)],.22,16),'uni','#bcd0ff',em=4);drapeau(I,a,-b,y+2.2,1.0,'#f0b23a');I.lampe(a,-b-2,y+.9,'#ffc060',22,.3)
    ponton(I,.2,-7.2,.42,0,2.2);ok=lambda x,z:all(math.hypot(x-a,z-b)>(2.0 if i==5 else 1.35) and not(abs(x-a)<.8 and 0<z-b<2.6) for i,(a,b,_) in enumerate(E)) and float(voie([(a[0],a[1],c[0],c[1]) for a,c in zip(E,E[1:])],.5)(np.array(x),np.array(z)))<.05
    decor(I,H,ray,SA,['#6f9f5a','#8ab05e','#5a8f5a'],ok,lambda x,z:not(abs(x-.2)<1.2 and z>4),(95,420,38));return S,H
# ===== C. Grand Line, le port =====
def navire(I,x,y,z,rz,s=1):
    M=Tr(x,y,z,rz=rz,s=s);A=lambda g,k,c,m=None,**q:I.add(g,k,c,M if m is None else M@m,**q);L=2.1
    def lar(t): return .62*(1-max(0,(t-.45)/.55)**2.2)*(1-.25*max(0,(.25-t)/.25)**2)
    def pont(t): return .62+.55*abs(t-.42)**2*2.2
    def co(u,v): t=u;a=(v-.5)*pi;w=lar(t);h=pont(t);e=abs(math.sin(a))**.65;return ((t-.5)*2*L+(0 if t<.9 else 0)+.25*(t>.98),math.copysign(w*e,math.sin(a)),-.35+(h+.35)*(1-math.cos(a)**.8 if math.cos(a)>0 else 1))
    A(grille(co,30,18),'planche','#8a5236',sm=True,vers=(0,-.3,-1));[A(tube([co(t,v) for t in np.linspace(0,1,24)],.035,6),'bois',c) for v,c in((0,'#e8c06a'),(1,'#e8c06a'),(.12,'#24505f'),(.88,'#24505f'))]
    A(([(co(t,v)[0],co(t,v)[1]*.96,pont(t)-.09) for t in np.linspace(0,1,20) for v in(0,1)],[(2*k,2*k+1,2*k+3,2*k+2) for k in range(19)]),'planche','#c89a62',vers=(0,0,1));A(box(.95,.95,.5,.75),'planche','#7a4630',Tr(-L*.8,0,0));A(box(1.05,1.05,.06,1.25),'bois','#e8c06a',Tr(-L*.8,0,0));[A(box(.16,.02,.2,.9),'uni','#ffbf60',Tr(-L*.8+q,u*.485,0),em=3) for q in(-.28,0,.28) for u in(-1,1)];[A(box(.02,.16,.2,.9),'uni','#ffbf60',Tr(-L*.8-.485,q,0),em=3) for q in(-.25,.05,.3)]
    A(tube([(L*.92,0,.95),(L*1.45,0,1.35)],[.06,.03],8),'bois','#6b4530')
    for mx,h,W in((-.75,3.1,1.35),(.35,3.7,1.6),(1.35,2.9,1.2)):
        A(tube([(mx,0,.4),(mx,0,h)],[.065,.035],8),'bois','#6b4530');zz=h-.25
        for k,(f,c) in enumerate(((.62,'#fff2da'),(1,'#fff2da'))):
            H_=.95 if k==0 else 1.2;w=W*f;t0=zz;A(tube([(mx+.06,-w/2,t0),(mx+.06,w/2,t0)],.028,6),'bois','#6b4530');A(grille(lambda u,v:(mx+.1+.34*math.sin(v*pi*.8)*math.sin(.35+u*2.4),(u-.5)*w*(1+.12*v),t0-v*H_*.93),12,9),'tissu',c,sm=True,vers=(1,-1,0));zz-=H_
        A(grille(lambda u,v:(mx+u*.5,.05*math.sin(u*7),h+.02-v*.17*(1-u*.6)),8,1),'tissu','#2fb3b8',vers=(0,-1,0))
    for a in((-.75,3.0),(.35,3.6),(1.35,2.8)): [A(tube([(a[0],0,a[1]),(a[0]-.35,u*.55,.8)],.008,3),'uni','#4a3a30') for u in(-1,1)]
    p=app(M,[(-L*1.0,0,1.5)])[0];A(sph(.1,8,6),'uni','#ffc060',Tr(-L*1.0,0,1.5),em=6);I.lampe(*p,'#ffc060',12,.1)
def phare(I,x,y,z,s=1):
    M=Tr(x,y,z,s=s);A=lambda g,k,c,m=None,**q:I.add(g,k,c,M if m is None else M@m,**q);A(cyl(.95,.85,.35,24,-.15),'bloc',BL);hs=np.linspace(.2,3.7,7)
    for k in range(6): r=lambda h:.62-.075*h;A(cyl(r(hs[k]),r(hs[k+1]),hs[k+1]-hs[k],28,hs[k]),'crepi','#fff4e4' if k%2==0 else '#2f9fb0',sm=False)
    A(cyl(.55,.6,.12,24,3.7),'pierre',BL);A(torus(.56,.02,28,5),'metal','#2b3354',Tr(0,0,4.05,rx=pi/2));[A(cyl(.015,.015,.25,5,3.8),'metal','#2b3354',Tr(.56*math.cos(q),.56*math.sin(q),0)) for q in np.arange(14)/14*TAU];A(cyl(.27,.27,.5,16,3.82),'uni','#ffe2a0',em=7);[A(box(.03,.03,.5,3.82),'metal','#2b3354',Tr(.29*math.cos(q),.29*math.sin(q),0)) for q in np.arange(8)/8*TAU];A(lathe([(.42,4.32),(.3,4.5),(.05,4.75),(.012,5.1)],20),'metal','#c9483a',sm=True)
    [baie(I,M@Tr(0,-(.6-.075*h),h),.08,.18) for h in(1.2,2.3)];A(box(.3,.1,.55),'planche','#7a4630',Tr(0,-.6,.2));I.lampe(x,y-.7*s,z+4.4*s,'#ffe0a0',30,.2)
def horloge(I,x,y,z):
    M=Tr(x,y,z);A=lambda g,k,c,m=None,**q:I.add(g,k,c,M if m is None else M@m,**q);c='#dcc7a0';A(box(1.25,1.25,.4,-.2),'bloc',c);A(box(.95,.95,3.6),'bloc',c);[A(box(.16,.16,4.6),'pierre',c,Tr(u*.45,v*.45)) for u in(-1,1) for v in(-1,1)];[A(box(1.12,1.12,.1,q),'pierre',c) for q in(1.2,2.4,3.5,4.55)];A(box(1.02,1.02,1.0,3.58),'bloc',c)
    for r in range(4): m=Tr(rz=r*pi/2);[baie(I,M@m@Tr(q,-.475,h),.08,.7,1.8) for q in(-.2,.2) for h in(.25,1.4)];A(lathe([(.38,0),(.38,.03),(.0001,.035)],32),'uni','#fff0cf',m@Tr(0,-.51,4.06,rx=pi/2),em=1.6);A(torus(.39,.03,32,6),'metal','#e0b050',m@Tr(0,-.54,4.06));A(tube([(0,-.56,4.06),(0,-.56,4.34)],.016,4),'uni','#20283f',m);A(tube([(0,-.56,4.06),(.17,-.56,3.98)],.02,4),'uni','#20283f',m)
    for i in range(4): a=pi/4+i*pi/2;p0,p1=[(.8*math.cos(q),.8*math.sin(q),4.65) for q in(a,a+pi/2)];A(([p0,p1,(0,0,6.3)],[(0,1,2)]),'tuile','#3f6f8a',lc=[(0,0,0),(1.13,0,0),(.56,1.7,0)])
    A(tube([(0,0,6.2),(0,0,6.75)],.02,5),'metal','#e0b050');I.lampe(x,y-1.2,z+4.2,'#ffd890',12,.2);I.lampe(x,y-1.1,z+.8,'#ffb860',8,.2)
def cabine(I,x,y,z,rz):
    M=Tr(x,y,z,rz=rz);A=lambda g,k,c,m=None:I.add(g,k,c,M if m is None else M@m);A(box(.4,.4,.95),'metal','#c8322b');A(box(.46,.46,.07,.93),'metal','#c8322b');A(sph(.21,12,6,(1,1,.35)),'metal','#c8322b',Tr(0,0,1.0))
    for r in range(4): I.add(box(.28,.02,.6,.2),'uni','#ffe6b0',M@Tr(rz=r*pi/2)@Tr(0,-.2,0),em=1.8);[I.add(box(.3,.02,.02,.3+.12*k),'metal','#c8322b',M@Tr(rz=r*pi/2)@Tr(0,-.215,0)) for k in range(5)];I.add(box(.02,.02,.6,.2),'metal','#c8322b',M@Tr(rz=r*pi/2)@Tr(0,-.215,0))
def manchot(I,x,y,z,rz,s=1):
    M=Tr(x,y,z,rz=rz,s=s);A=lambda g,c,m=None,**q:I.add(g,'uni',c,M if m is None else M@m,sm=True,ou='vert',**q);A(sph(.26,18,12,(1,.9,1.3)),'#22345c',Tr(0,0,.36));A(sph(.22,18,12,(1,.8,1.2)),'#fff8ea',Tr(0,-.07,.33));A(sph(.2,18,12),'#22345c',Tr(0,0,.76));[A(sph(.085,12,8,(1,.6,1.1)),'#fff8ea',Tr(u*.075,-.145,.77)) for u in(-1,1)];[A(sph(.028,8,6),'#101420',Tr(u*.07,-.2,.79)) for u in(-1,1)];A(sph(.045,10,6,(1.1,1.5,.6)),'#ffa62e',Tr(0,-.21,.715));A(lathe([(.2,.56),(.23,.6),(.2,.65)],18),'#2fb3b8');[A(sph(.09,10,6,(1,1.4,.35)),'#ffa62e',Tr(u*.12,-.1,.03)) for u in(-1,1)];A(sph(.1,10,8,(.35,.8,2)),'#22345c',Tr(-.27,0,.4,ry=.35));A(sph(.1,10,8,(.35,.8,2)),'#22345c',Tr(.33,0,.66,ry=-2.4+pi*1))
def port(I):
    ray=9.6;K=.85
    def H(x,z):
        x=np.asarray(x,float);z=np.asarray(z,float);d=cote(5,ray,x,z);p=1-liss(.6,1,d);r=np.hypot(x,(z-1.4)*1.05);m=(crete(x*.22+31,z*.22+7)*4.2+2.2*np.exp(-((x-3.6)**2/6+(z+5.6)**2/3))+1.6*np.exp(-((x+4.6)**2/5+(z+4.6)**2/3)))*liss(5.6,7.6,r)*liss(3,-2,z);h=p*(1.0+fbm(x*.4,z*.4)*.4)+m*p**.5;h=mix(h,K,(1-liss(5.7,6.8,r))*p**.4*liss(4.5,1.5,z));e=np.maximum(1-liss(3.55,3.95,r),(1-liss(1.9,3.3,np.abs(x)))*liss(1.5,2.5,z));return fini(mix(h,-1.1,e),d)+.12*0
    S=terrain(5,H,ray,lambda x,z:((np.hypot(x,(z-1.4)*1.05)<6.0)&(z<3.4))*.9);P=lambda x,z,dy=0:(x,-z,float(H(x,z))+dy);q0=K-.25
    I.add(lathe([(3.62,-1),(3.62,q0+.08),(5.15,q0+.08),(5.15,-.4)],64,False,-.32,pi+.32),'bloc','#cdbb9c',Tr(0,-1.4,0));I.add(lathe([(3.56,q0-.1),(3.56,q0+.14),(3.78,q0+.14),(3.78,q0)],64,False,-.32,pi+.32),'pierre','#e6d8bd',Tr(0,-1.4,0));zq=q0+.08
    for k in range(17): a=-.25+(pi+.5)*k/16;I.add(cyl(.06,.075,.2,8),'metal','#2b3354',Tr(3.95*math.cos(a),-1.4+3.95*math.sin(a),zq))
    navire(I,-.35,-1.5,-.05,-.95,1.08);horloge(I,0,3.9,zq)
    MU=['#f3dcb4','#9fd0c8','#f0b9a0','#f7ead0','#a9c0e0','#e8c06a'];TO=['#c2543a','#3f6f8a','#9c4038','#d0743e']
    for k,a in enumerate((.28,.66,1.05,2.09,2.48,2.86)): maison(I,5.35*math.cos(a),-1.4+5.35*math.sin(a),zq,a-pi/2,1.15,1.0,1.4+.12*(k%2),MU[k],TO[k%4],True,1,['#2f7f8a','#b5533a','#3f5f9a'][k%3])
    phare(I,*P(5.55,3.9,-.05),1.05);cabine(I,-1.25,2.75,zq,.25);manchot(I,2.95,1.35,zq,-.45,1.15)
    for a in(.1,.5,.86,1.25,1.9,2.28,2.68,3.05): lanterne(I,4.2*math.cos(a),-1.4+4.2*math.sin(a),zq,1.05,'#ffc060',4)
    for k in range(20): a=.05+3.05*rnd.random();r=4.15+.6*rnd.random();gens(I,r*math.cos(a),-1.4+r*math.sin(a),zq,rnd.random()*6,CC[rnd.randrange(7)],CC[rnd.randrange(7)],['debout','debout','accuse','fete'][rnd.randrange(4)],1.05)
    for a in(.42,1.45,2.6): [tonneau(I,4.5*math.cos(a)+.3*j,-1.4+4.5*math.sin(a),zq) for j in range(2)];caisse(I,4.5*math.cos(a)-.3,-1.4+4.5*math.sin(a),zq,.26,.4)
    pirogue(I,2.4,-3.1,-.04,1.9,c=('#2f9fb8','#fff0d8','#e8475f'));pirogue(I,-2.7,-.2,-.04,1.0,c=('#e8c06a','#2f7f8a','#fff0d8'))
    for x,z,h,i,d in((-5.6,3.6,2.6,.7,3.4),(-6.3,2.4,3.0,.8,2.8),(-4.9,4.7,2.3,.6,4.),(6.7,2.2,2.7,.7,.2),(4.6,5.2,2.1,.6,-1.2)): palmier(I,*P(x,z),h,i,d)
    r_=lambda x,z:math.hypot(x,z-1.4);decor(I,H,ray,SA,['#6f9f5a','#8ab05e','#5a8f5a'],lambda x,z:r_(x,z)>6.6 and math.hypot(x-5.5,z-3.9)>1.6 or z>3.6 and math.hypot(x-5.5,z-3.9)>1.6 and rnd.random()<.05,lambda x,z:True,(70,360,40),'#a08c80');return S,H
F=dict(campus=(campus,(-4.5,-31,16),(0,.2,1.3),36),ascension=(ascension,(-3.6,-31,17),(0,.4,2.9),36),port=(port,(-5,-31,16.5),(.3,.2,1.3),37))
def mer(HS,W=90):
    n=340;g=np.concatenate([[-300,-120],np.linspace(-34,34,n),[120,300]]);X,Y=np.meshgrid(g,g);Z=np.full(X.shape,-1.);
    for H,ox,oy in HS: Z=np.maximum(Z,H(X-ox,-(Y-oy)))
    N=len(g);me=bpy.data.meshes.new('mer');I=np.arange(N*N).reshape(N,N);q=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4);me.from_pydata(np.stack([X,Y,0*X],-1).reshape(-1,3).tolist(),[],q.tolist());a=me.attributes.new('prof','FLOAT','POINT');a.data.foreach_set('value',np.clip(Z,-1,.3).ravel().astype(np.float32));o=bpy.data.objects.new('mer',me);bpy.context.scene.collection.objects.link(o)
    m=bpy.data.materials.new('mer');m.use_nodes=True;nt=m.node_tree;N_=nt.nodes;L=nt.links.new;b=N_['Principled BSDF'];at=N_.new('ShaderNodeAttribute');at.attribute_name='prof';r=N_.new('ShaderNodeValToRGB');mp=N_.new('ShaderNodeMapRange');mp.inputs[1].default_value=-1;mp.inputs[2].default_value=.1;no=N_.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=2.4;no.inputs['Detail'].default_value=5;ge=N_.new('ShaderNodeNewGeometry');L(ge.outputs['Position'],no.inputs['Vector']);ad=N_.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=.22;L(no.outputs[0],ad.inputs[0]);L(at.outputs['Fac'],ad.inputs[2]);L(ad.outputs[0],mp.inputs[0]);L(mp.outputs[0],r.inputs[0]);e=r.color_ramp.elements;e[0].position=.12;e[0].color=(*hx('#16406b'),1);e[1].position=1;e[1].color=(*hx('#e8f6f2'),1)
    for p,c in((.5,'#1f7f95'),(.8,'#58c0b8'),(.92,'#8fdccb')): k=e.new(p);k.color=(*hx(c),1)
    L(r.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.12;b.inputs['IOR'].default_value=1.33;w=N_.new('ShaderNodeTexNoise');w.inputs['Scale'].default_value=1.6;w.inputs['Detail'].default_value=4;L(ge.outputs['Position'],w.inputs['Vector']);u=N_.new('ShaderNodeBump');u.inputs['Strength'].default_value=.35;u.inputs['Distance'].default_value=.12;L(w.outputs[0],u.inputs['Height']);L(u.outputs[0],b.inputs['Normal']);me.materials.append(m)
def scene():
    sc=debut();ciel(sc,[((-.72,-.5,.42),'#ffb884',3.0,.06),((.5,.8,.35),'#8f9dff',1.0,.3)],None,None,'#5a6cc0','#f0b0a0',.85)
    for o in sc.objects:
        if o.name.startswith('soleil.'): o.visible_glossy=False
    return sc
def rendu(sc,f,pos,cible,foc,w,h,ech):
    c=bpy.data.cameras.new('c');c.angle=math.radians(foc);o=bpy.data.objects.new('c',c);o.location=pos;o.rotation_euler=(Vector(cible)-Vector(pos)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o);sc.camera=o;sc.render.resolution_x=w;sc.render.resolution_y=h;sc.cycles.samples=ech;sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.04;sc.cycles.use_denoising=True;sc.cycles.denoiser='OPENIMAGEDENOISE';sc.cycles.sample_clamp_indirect=4;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.45;sc.render.image_settings.file_format='PNG';sc.render.image_settings.compression=5;sc.render.filepath=f;bpy.ops.render.render(write_still=True)
def pose_ile(sc,f,ox=0,oy=0):
    avant=set(sc.objects);I=Ile();S,H=f(I);I.objet('props');I.objet('vert')
    for o in set(sc.objects)-avant: o.location.x+=ox;o.location.y+=oy
    return H,ox,oy
if __name__=='__main__':
    n=sys.argv[1];w,h,e=map(int,sys.argv[2:5]);t=time.time();sc=scene()
    if n=='site': HS=[pose_ile(sc,campus,-1.6,-8),pose_ile(sc,port,4.6,14.5)];mer(HS);v=((-2,-74,43),(.7,-6,-3.6),32)
    else: f,p,c,a=F[n];mer([pose_ile(sc,f)]);v=(p,c,a)
    print(n,'scène',round(time.time()-t),flush=True);rendu(sc,f'/tmp/w/{n}.png',*v,w,h,e);print('rendu',round(time.time()-t))
