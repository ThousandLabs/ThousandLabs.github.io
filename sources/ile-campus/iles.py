from objets import *
def seme(H,ray,n,ok,mi=.5,seed=3):
    r=random.Random(seed);L=[];k=0
    while len(L)<n and k<n*60:
        k+=1;a=r.random()*TAU;d=math.sqrt(r.random())*ray;x,z=math.cos(a)*d,math.sin(a)*d;y=float(H(x,z));e=.12;p=math.hypot(float(H(x+e,z))-y,float(H(x,z+e))-y)/e
        if ok(x,z,y,p) and all((x-q[0])**2+(z-q[1])**2>mi*mi for q in L): L.append((x,z,y))
    return L
def cote(i,ray,x,z): a=np.arctan2(z,x);return np.hypot(x,z)/(ray*(.82+.34*fbm(np.cos(a)*1.4+i*9+4,np.sin(a)*1.4+6)))
def fini(h,d): return h-.75*liss(.72,1.1,d)-.25
# ===== 1. New World =====
def ile0(I):
    ray=9.5
    def H(x,z):
        x=np.asarray(x,float);z=np.asarray(z,float);d=cote(0,ray,x,z);p=1-liss(.55,1,d);f=liss(.12,.8,np.hypot(x+3.2,z+4.4)/6.2);m=crete(x*.19+3,z*.19)*7.6*(1-f)*p;h=p*(1.05+fbm(x*.3,z*.3)*.55)+np.where(m>3.1,3.1+(m-3.1)*.42,m)
        for cx,cz,r,y in((1.2,-.6,1.9,1.35),(-2,3.6,2.0,1.02),(4.9,-2.7,1.6,1.5),(3.1,3.5,1.6,1.02),(-4.9,.9,1.3,1.35)): t=1-liss(r*.75,r*1.45,np.hypot(x-cx,z-cz));h=mix(h,y,t)
        return fini(h,d)
    ch=lambda x,z:np.maximum.reduce([(1-liss(.9,1.7,np.hypot(x+2,z-3.6)))*.9]+[(1-liss(.25,.55,np.abs((x-a)*(e-b)-(z-b)*(c-a))/math.dist((a,b),(c,e))))*(((x-a)*(c-a)+(z-b)*(e-b))>0)*(((x-c)*(a-c)+(z-e)*(b-e))>0) for a,b,c,e in((-2,3.6,1,.9),(1,.9,4.6,-1.6),(-2,3.6,2.6,4.2),(-2,3.6,-4.6,1.4))]);S=terrain(0,H,ray,ch);P=lambda x,z,dy=0:(x,-z,float(H(x,z))+dy)
    grande_roue(I,*P(1.2,-.6),-.35+.0);chaises(I,*P(4.9,-2.7));chapiteau(I,*P(3.7,2.9),.82,.78,'#e8475f');chapiteau(I,*P(1.2,4.75),.55,.6,'#2f9fb8');chapiteau(I,*P(5.35,1.35),.6,.62,'#f0a531');etal(I,*P(2.3,4.5),.2,'#58a86a');scene(I,*P(-4.75,.75),.6);feu_camp(I,*P(-2,3.6));I.lampe(-2,-3.6,float(H(-2,3.6))+.9,'#ff8a35',55,.25)
    for a in(.5,1.6,2.9,4.1): banc(I,*P(-2+math.cos(a)*1.0,3.6+math.sin(a)*1.0),-a+pi/2)
    C=['#e8475f','#2f9fb8','#f0a531','#7d57b5','#58a86a','#ff8fb0','#3f6fc0'];po=['danse','fete','debout','danse']
    for k in range(9): a=k/9*TAU+.2;r=1.35+.3*(k%2);x,z=-2+math.cos(a)*r,3.6+math.sin(a)*r;gens(I,*P(x,z),math.atan2(-(3.6-z),(-2-x))+pi/2,C[k%7],C[(k+3)%7],po[k%4],1.05)
    for x,z,r in((-.1,1.7,.4),(.35,1.55,-2.2),(2.6,.7,1.),(3.2,.9,-1.5),(4.1,-.9,.2),(3.1,4.3,2.6),(-3.6,2.1,2.6),(-3.2,1.75,2.5),(-4.0,2.5,2.9),(.1,5.4,1.2),(4.4,3.7,.4)): gens(I,*P(x,z),r,C[rnd.randrange(7)],C[rnd.randrange(7)],po[rnd.randrange(4)],1.05)
    # guirlandes
    Q=[(-4.0,2.9),(-3.0,5.1),(-.5,5.5),(1.95,5.4),(4.3,4.1),(5.9,2.2),(5.6,-.6)];W=[]
    for x,z in Q: p=P(x,z);I.add(cyl(.035,.028,1.75,7,-.1),'bois','#6b4530',Tr(*p));W.append((x,-z,p[2]+1.62))
    for a,b in zip(W,W[1:]):
        L=[(mix(a[0],b[0],t),mix(a[1],b[1],t),mix(a[2],b[2],t)-math.sin(t*pi)*.42) for t in np.linspace(0,1,13)];I.add(tube(L,.008,3),'uni','#4a3530')
        for k,q in enumerate(L[1:-1]): I.add(sph(.045,7,5),'uni',['#ffd070','#ff8fc0','#8fd8ff','#ffe9b0'][k%4],Tr(q[0],q[1],q[2]-.05),em=4,sm=True)
        I.pt('halo',*L[6],c='#ffc880',s=1.1);I.lampe(L[6][0],L[6][1],L[6][2]-.25,'#ffc080',4,.4)
    ponton(I,-5.2,-6.3,.34,-.5);pirogue(I,-2.2,-7.05,.42,.35);pirogue(I,.4,-7.3,.4,-.5,c=('#2f9fb8','#fff0d8','#e8475f'));I.pt('bateau',-6.9,-8.9,0)
    for x,z,c in((2.9,6.2,'#2f9fb8'),(4.5,5.4,'#e8475f'),(6.4,3.6,'#f0a531')): parasol(I,*P(x,z),c)
    for x,z in((3.0,.3),(-1.0,2.0),(5.9,-1.2)): lanterne(I,*P(x,z))
    for x,z in((1.9,4.9),(2.75,4.95),(-5.6,2.2)): tonneau(I,*P(x,z));caisse(I,*P(x+.35,z+.1),.24,.4)
    for x,z,h,i,d in((-5.3,4.3,2.7,.7,3.5),(-5.9,3.2,3.2,.9,2.7),(-6.6,1.7,2.5,.6,3.),(6.7,1.4,2.8,.8,-.3),(7.0,-.3,3.1,.9,.3),(6.3,-3.6,2.7,.5,.9),(-7.0,3.9,2.3,.8,3.2),(3.2,-4.0,2.9,.5,1.4),(2.2,-4.7,2.4,.6,2.),(-6.9,-1.2,2.6,.7,2.7)): palmier(I,*P(x,z),h,i,d)
    lib=lambda x,z,y,p:.72<y<3.6 and p<.75 and math.hypot(x+2,z-3.6)>2.2 and math.hypot(x-1.2,z+.6)>2.1 and math.hypot(x-4.9,z+2.7)>1.8 and math.hypot(x-3.6,z-3)>1.3 and math.hypot(x+4.7,z-.8)>1.6
    for x,z,y in seme(H,8,46,lib,.7): buisson(I,x,-z,y,.16+rnd.random()*.2,['#6f9a3e','#8aa83f','#4f8a48'][rnd.randrange(3)],3)
    for x,z,y in seme(H,8.5,420,lambda x,z,y,p:.62<y<4 and p<.9 and math.hypot(x+2,z-3.6)>1.8 and math.hypot(x-1.2,z+.6)>1.7,.12,8): touffe(I,x,-z,y,.13+rnd.random()*.1,['#93b04a','#a9b85a','#7da043'][rnd.randrange(3)],4)
    for x,z,y in seme(H,8,40,lib,.5,5): fleurs(I,x,-z,y,['#ff8fb0','#ffe08a','#fff4e0','#e8475f'][rnd.randrange(4)])
    for x,z,y in seme(H,9.6,34,lambda x,z,y,p:-.3<y<.35 and not(-7<x<2 and z>4.6),.75,9): rocher(I,x,-z,y+.02,.16+rnd.random()**2*.55,'#b07a58')
    for x,z,y in seme(H,6.5,9,lambda x,z,y,p:1.2<y<2.4 and p>.7,.9,4): rocher(I,x,-z,y-.08,.2+rnd.random()*.3,'#b98060')
    return S,H
# ===== 2. Showdown =====
def ile1(I):
    ray=9;Y0=1.5
    def H(x,z):
        x=np.asarray(x,float);z=np.asarray(z,float);d=cote(1,ray,x,z);p=1-liss(.5,1,d);r=np.hypot(x,z);av=liss(.2,.75,z/(r+.01));mur=liss(5.4,6.7,r)*(1-liss(7.2,9.0,r))*(1-av);h=p*(1.35+fbm(x*.5,z*.5)*.45)+mur*np.minimum(crete(x*.3+9,z*.3)*4.6,2.3+crete(x*.3+9,z*.3)*.8)*p**.3;t=1-liss(5.0,6.0,r);return fini(mix(h,Y0,t*(1-liss(.9,1,d))),d)
    ch=lambda x,z:np.maximum((np.hypot(x,z)<5.6)*.75,(1-liss(.55,1.0,np.abs(x+.25*np.sin(z))))*(z>3)*.9);S=terrain(1,H,ray,ch);P=lambda x,z,dy=0:(x,-z,float(H(x,z))+dy);b=Y0-.27
    # sol
    I.add(cyl(4.15,4.1,.16,72,b),'bloc','#c79468');I.add(cyl(3.75,3.7,.16,72,b+.16),'bloc','#cf9d70');I.add(cyl(3.45,3.45,.1,72,b+.3),'pierre','#e0b585');I.add(lathe([(.0001,0),(3.38,0)],72,False),'dalle','#e2b583',Tr(0,0,b+.402));ys=b+.4
    [I.add(torus(3.42,.05,72,6),'pierre','#edc697',Tr(0,0,ys,rx=pi/2),sm=True)]
    # gradins et arcades à l'arrière
    for k in range(4): I.add(lathe([(4.3+.3*k,b),(4.3+.3*k,b+.38+.24*k),(4.6+.3*k,b+.38+.24*k),(4.6+.3*k,b)],56,False,.12,pi-.12),'bloc',['#d3a274','#c9966a'][k%2]);[I.add(([(q*math.cos(a),q*math.sin(a),zz) for q,zz in((4.3+.3*k,b),(4.3+.3*k,b+.38+.24*k),(4.6+.3*k,b+.38+.24*k),(4.6+.3*k,b))],[(0,1,2,3) if a<1 else (3,2,1,0)]),'bloc','#c9966a') for a in(.12,pi-.12)]
    n=11;da=(pi-.1)/n
    for k in range(n):
        a=.05+da*(k+.5);arcade(I,5.85,a,da,b,2.15)
        if 1<=k<=6: arcade(I,5.85,a,da,b+2.24,1.75,.36,hn=0 if 2<=k<=5 else 1.1)
        if k in(3,4): arcade(I,5.85,a,da,b+4.08,1.3,.32,hn=.75)
    for k in range(n+1): a=.05+da*k;I.add(cyl(.13,.12,2.1,10),'pierre','#e6bd8e',Tr(5.6*math.cos(a),5.6*math.sin(a),b),sm=True)
    for s in(-1,1): colonne(I,s*4.55,1.0,b,2.7);colonne(I,s*4.75,-.75,b,1.9 if s>0 else 2.6,casse=s>0);colonne(I,s*3.95,-2.6,b,1.0 if s<0 else 2.3,casse=s<0)
    I.add(tube([(2.9,-4.6,b+.24),(4.3,-4.1,b+.26)],.19,16),'pierre',PI);I.add(tube([(-5.3,-2.6,b+.2),(-4.5,-3.3,b+.18)],.18,16),'pierre',PI)
    for s,c in((-1,'#d8482a'),(1,'#2a7fc4')):
        for a in(.62,1.12): q=pi/2-s*a;banniere(I,5.52*math.cos(q),5.52*math.sin(q),b+.55,q-pi/2,c,1.75)
        I.add(box(1.0,1.0,.55),'bloc','#c9966a',Tr(s*2.75,3.05,b+.2));guerrier(I,s*2.75,3.05,b+.75,-pi/2-s*.55,2.05,PI,PI,'fixe',geant=True)
        brasero(I,s*2.75,-1.9,ys-.02,'#ff7a24' if s<0 else '#3aa0ff',s>0);brasero(I,s*2.95,1.55,ys-.02,'#ff7a24' if s<0 else '#3aa0ff',s>0)
    guerrier(I,-1.24,.18,ys,-.1,1.32,'#d8482a','#b8341c','ga');guerrier(I,1.24,.18,ys,pi+.1,1.32,'#2a7fc4','#1c5f9e','gb')
    # spectateurs sur les gradins
    C=['#d8482a','#2a7fc4','#f0c060','#8f6ab0','#58a07a','#f0e0c8']
    for k in range(4):
        for j in range(17):
            if rnd.random()<.52: a=.3+(pi-.6)*(j+rnd.random()*.6)/17;r=4.45+.3*k;gens(I,r*math.cos(a),r*math.sin(a),b+.38+.24*k,a-pi/2,C[rnd.randrange(2) if rnd.random()<.6 else rnd.randrange(6)],C[rnd.randrange(6)],['fete','debout','fete'][rnd.randrange(3)],.8,robe=True)
    # escalier vers la mer, ponton
    for k in range(9): z=4.2+.3*k;h=Y0-.08-.155*k;I.add(box(1.7-.02*k,.34,.5),'bloc','#cf9d70',Tr(.25*math.sin(z)*-.4,-z,h-.42))
    ponton(I,.1,-6.75,.36,0,2.2)
    for x,z in((-1.15,4.6),(1.15,4.6),(-1.2,6.2),(1.2,6.2)): lanterne(I,*P(x,z),.95)
    for x,z,h in((-5.9,1.4,2.1),(-6.3,.3,1.7),(6.0,1.5,2.2),(6.5,.4,1.8),(-4.6,4.3,1.8),(4.9,3.9,2.0),(5.6,2.9,1.5),(-5.6,3.2,1.5),(-6.9,-1.5,1.6),(7.1,-1.2,1.7)): cypres(I,*P(x,z),h)
    lib=lambda x,z,y,p:.55<y<4 and p<.85 and math.hypot(x,z)>5.3 or .55<y and p<.7 and math.hypot(x,z)>4.5 and z>2.4 and abs(x)>1.2
    for x,z,y in seme(H,8,30,lib,.6): buisson(I,x,-z,y,.14+rnd.random()*.16,['#8a9444','#a3a24c','#6f8a45'][rnd.randrange(3)],3)
    for x,z,y in seme(H,8.4,330,lib,.13,6): touffe(I,x,-z,y,.13+rnd.random()*.1,['#b5a954','#9aa04c','#c9b45e'][rnd.randrange(3)],4)
    for x,z,y in seme(H,9.2,34,lambda x,z,y,p:-.3<y<.4 and not(abs(x)<1.4 and z>4),.75,9): rocher(I,x,-z,y+.02,.18+rnd.random()**2*.6,'#b57f5a')
    for x,z,y in seme(H,8.4,8,lambda x,z,y,p:.8<y<2 and p>.6 and math.hypot(x,z)>6.2,.9,4): rocher(I,x,-z,y-.08,.22+rnd.random()*.3,'#b57f5a')
    for x,z in((-3.6,3.5),(3.4,3.7),(-4.9,2.2),(4.4,2.6)): [I.add(box(.3+.2*rnd.random(),.28,.24),'pierre',PI,Tr(x+rnd.random()*.7,-z-rnd.random()*.6,b+.2,rz=rnd.random()*3,rx=rnd.random()*.4)) for _ in range(3)]
    return S,H
# ===== 3. Full Moon =====
def ile2(I):
    ray=9.5
    def H(x,z):
        x=np.asarray(x,float);z=np.asarray(z,float);d=cote(2,ray,x,z);p=1-liss(.5,.97,d);a=np.hypot(x,z-.4);pl=1-liss(4.3,6.0,a);e=np.hypot((x+4.3)*1.0,(z+3.4)*1.0);ep=(1-liss(.55,2.5,e+.35*(bruit(x*1.4,z*1.4)-.5)))*4.6;h=p*(1.0+crete(x*.22+21,z*.22+4)*2.9)*mix(1,.15,pl)+pl*1.7;t=1-liss(.5,.8,e);h=np.maximum(h,1.2*p+ep*p**.4);return fini(h+p*fbm(x*.6,z*.6)*.28*liss(3.2,4.4,a)*(1-t),d)
    fx,fz=.15,1.5;L=[(fx,fz,-2.4,.75),(fx,fz,-1.3,-.75),(fx,fz,.3,-1.6),(fx,fz,1.95,-.6),(fx,fz,2.9,.9),(fx,fz,.2,6.3),(1.9,-.6,4.7,-1.5)]
    def ch(x,z):
        m=(1-liss(.9,1.8,np.hypot(x-fx,z-fz)))
        for a,b,c,e in L: D=math.dist((a,b),(c,e));q=np.clip(((x-a)*(c-a)+(z-b)*(e-b))/D**2,0,1);m=np.maximum(m,1-liss(.16,.42,np.hypot(x-a-q*(c-a),z-b-q*(e-b))+.18*(bruit(x*3,z*3)-.5)))
        return m
    S=terrain(2,H,ray,ch);P=lambda x,z,dy=0:(x,-z,float(H(x,z))+dy);MU=['#f3dcb4','#e8bd92','#f7ead0','#dfb08c'];TO=['#c2543a','#9c4038','#d0743e','#8a4456']
    for x,z,r,w,d,h,i,et,v in((-2.85,.15,.75,1.15,1.05,1.35,0,1,'#4f8a86'),(-1.55,-1.65,.3,1.2,1.1,1.5,1,1,'#b5533a'),(2.05,-1.35,-.4,1.3,1.1,1.45,2,1,'#5a7fae'),(3.25,.45,-.85,1.1,1.0,1.3,3,1,'#6f9a4e'),(-3.45,2.25,1.15,.95,.95,.72,2,0,None),(3.5,2.5,-1.2,.95,.9,.72,1,0,None)): maison(I,*P(x,z),r,w,d,h,MU[i],TO[i],bool(et),1,v)
    eglise(I,*P(.3,-2.35),0);puits(I,*P(1.75,.75));moulin(I,*P(5.0,-1.9),-.35);feu_camp(I,*P(fx,fz));I.lampe(fx,-fz,float(H(fx,fz))+.95,'#ff8a38',75,.28)
    for a in(.3,1.5,2.7,3.9,5.2): banc(I,*P(fx+math.cos(a)*1.0,fz+math.sin(a)*1.0),-a+pi/2,.6)
    C=['#c2473a','#2f7f86','#d9912f','#7b4a9e','#b83f74','#3f69a8','#5f8f4a']
    for k in range(10): a=k/10*TAU+.15;r=1.0 if k%2 else 1.5;x,z=fx+math.cos(a)*r,fz+math.sin(a)*r;q=P(x,z);gens(I,q[0],q[1],q[2]+(.1 if k%2 else 0),math.atan2(-(fz-z),fx-x)+pi/2,C[k%7],C[(k+2)%7],'assis' if k%2 else ['accuse','debout','fete'][k%3],1.05,robe=not k%2)
    for x,z,r in((-1.5,.2,.5),(2.3,.1,-.4),(.5,3.9,3.)): gens(I,*P(x,z),r,C[rnd.randrange(7)],C[rnd.randrange(7)],'debout',1.05)
    q=float(H(-4.3,-3.4));loup(I,-4.35,3.4,q-.05,-.22,1.18)
    for x,z in((-1.0,.55),(1.35,2.75),(-1.1,2.9),(1.1,-.35),(.95,5.0)): lanterne(I,*P(x,z),1.0,p=4)
    cloture(I,[(-4.4,3.3),(-3.1,3.6),(-2.3,4.2),(-1.0,4.6)],H);cloture(I,[(1.3,4.6),(2.6,4.2),(3.9,3.7)],H);cloture(I,[(3.9,-.6),(4.4,-1.0)],H);charrette(I,*P(-2.2,3.1),.6);[tonneau(I,*P(x,z)) for x,z in((2.75,1.35),(2.5,1.5),(-2.0,1.05))];[I.add(caillou(.26,k,12,8,.9),'chaume','#d9b04f',Tr(*P(x,z,.12))) for k,(x,z) in enumerate(((3.0,3.4),(3.4,3.55),(3.2,3.1),(4.4,-.3)))]
    for k in range(12): x,z=2.2+.27*(k%4)+rnd.random()*.1,3.3-.0+.22*(k//4);I.add(sph(.075,9,6,(1,1,.75)),'uni','#e8842a',Tr(*P(x-.3,z,.05)),sm=True)
    lib=lambda x,z,y,p:.5<y<5.2 and p<1.5 and math.hypot(x,z-.4)>4.75 and not(z>3.2 and abs(x)<2.3) and math.hypot(x+4.3,z+3.4)>1.2 and math.hypot(x-5,z+1.9)>1.0
    for x,z,y in seme(H,8.3,92,lib,.52): sapin(I,x,-z,y,1.15+rnd.random()*.95,['#3f7048','#4d7c46','#356349','#5a8548'][rnd.randrange(4)])
    l2=lambda x,z,y,p:.5<y<5 and p<.9 and ch(np.array(x),np.array(z))<.3
    for x,z,y in seme(H,8.4,380,l2,.13,6): touffe(I,x,-z,y,.12+rnd.random()*.1,['#6f9a4a','#8aa652','#5a8a48'][rnd.randrange(3)],4)
    for x,z,y in seme(H,5,26,lambda x,z,y,p:l2(x,z,y,p) and math.hypot(x,z-.4)>3.4,.5,7): buisson(I,x,-z,y,.13+rnd.random()*.13,'#5f8a48',3)
    for x,z,y in seme(H,5.5,34,l2,.5,11): fleurs(I,x,-z,y,['#ff8fb0','#ffe08a','#fff4e0','#b58af0'][rnd.randrange(4)])
    for x,z,y in seme(H,9.6,34,lambda x,z,y,p:-.3<y<.4,.75,9): rocher(I,x,-z,y+.02,.18+rnd.random()**2*.55,'#8f7678')
    for a in np.arange(7)/7*TAU: rocher(I,-4.3+math.cos(a)*1.35,3.4+math.sin(a)*1.35,float(H(-4.3+math.cos(a)*1.35,-3.4-math.sin(a)*1.35))+.05,.3+rnd.random()*.25,'#8f7678')
    ponton(I,.2,-6.6,.36,0,2.6);pirogue(I,1.35,-8.2,-.04,1.45,c=('#8f4a3a','#e0b050','#3f6f7a'));I.pt('bateau',-3,-9.4,0);return S,H
LUM={0:([((-.62,-.72,.52),'#ffc486',4.2,.05),((.35,.9,.25),'#ff8a5a',1.6,.2)],'#8f8ad0','#ffb890',.95),1:([((-.7,-.6,.5),'#ffc080',4.4,.04),((.3,.9,.3),'#ff8a5a',1.4,.2)],'#8f8ad0','#ffb890',.9),2:([((-.6,-.62,.6),'#ffd8b0',3.6,.06),((.35,.9,.3),'#ff9a7a',1.1,.2)],'#a09ad8','#ffc4a8',1.0)}
VUE={0:((-5.5,-16.5,4.8),(-1.6,1,2.4)),1:((-4,-14,6.4),(-1.2,.6,1.9)),2:((.6,-15.5,6.6),(-.8,0,2.6))}
