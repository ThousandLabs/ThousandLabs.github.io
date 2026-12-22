from lib import *
pi=math.pi
def pose(I,f,M,**k):
    """rejoue une fonction qui ajoute des pièces en repère local"""
    f(lambda g,kind,col,m=None,**q:I.add(g,kind,col,M if m is None else M@m,**{**k,**q}))
# ---------- végétation ----------
def palmier(I,x,y,z,h=2.6,inc=.5,dir=0):
    P=[(x+math.cos(dir)*inc*(t**1.7),y+math.sin(dir)*inc*(t**1.7),z-.15+h*t) for t in np.linspace(0,1,9)];I.add(tube(P,[.105-.05*t+(.02 if k%2 else 0) for k,t in enumerate(np.linspace(0,1,9))],7),'bois','#8a6242',ou='vert',sm=True);s=P[-1]
    for k in range(3): a=rnd.random()*TAU;I.add(sph(.07,7,5),'uni','#6b4326',Tr(s[0]+math.cos(a)*.1,s[1]+math.sin(a)*.1,s[2]-.08),ou='vert',sm=True)
    n=13
    for i in range(n):
        a=i/n*TAU+rnd.random()*.3;L=1.15+rnd.random()*.35;tomb=.55+rnd.random()*.75;mont=.35+.35*(i%2);V=[];F=[];ve=[];m=15
        for q in range(m+1):
            t=q/m;r=L*t;zz=mont*t*1.1-tomb*t*t*1.25;V.append((r,0,zz));ve.append(t)
        for q in range(m):
            t=(q+.4)/m;lg=.34*math.sin(pi*min(1,t*.9+.14))**.6
            for sg in(-1,1):
                b=len(V);V+=[(L*(t+.17*(1.15-t))+.04,sg*lg,mont*t*1.1-tomb*t*t*1.25-lg*(.35+.3*(q%2)))];ve.append(t+.15);F.append((q,q+1,b) if sg<0 else (q+1,q,b))
        c=['#7fae3f','#5f9438','#94b84a'][i%3];I.add((V,F),'feuille',c,Tr(*s,rz=a),ou='vert',vent=np.array(ve)*.09)
def buisson(I,x,y,z,r=.3,c='#6f9a3e',n=4):
    from colorsys import rgb_to_hls
    I.add(sph(r*.8,9,6,(1,1,.8)),'feuille',hx(c)*.55,Tr(x,y,z+r*.35),ou='vert',sm=True,vent=.008);V=[];F=[];ve=[]
    for k in range(int(46+170*r)):
        a=rnd.random()*TAU;b=math.asin(rnd.random()*1.1-.1);q=r*(.82+rnd.random()*.3);p=np.array([math.cos(a)*math.cos(b),math.sin(a)*math.cos(b),math.sin(b)*.85]);t=np.array([-math.sin(a),math.cos(a),0]);u=np.cross(p,t);w=r*.11+.014;o=np.array([x,y,z+r*.35])+p*q;d=p*.75+u*(rnd.random()*1.2-.2);e=len(V);V+=[o-t*w,o+t*w,o+d*w*4.2];F.append((e,e+1,e+2));ve+=[.01,.01,.03]
    I.add((V,F),'feuille',c,ou='vert',vent=np.array(ve))
def touffe(I,x,y,z,h=.16,c='#8fb04a',n=5):
    V=[];F=[];ve=[]
    for _ in range(n): a=rnd.random()*TAU;b=a+rnd.random()-.5;w=.018+h*.09;o=h*.25*rnd.random();px,py=x+math.cos(b)*o,y+math.sin(b)*o;k=len(V);V+=[(px-math.sin(a)*w,py+math.cos(a)*w,z-.03),(px+math.sin(a)*w,py-math.cos(a)*w,z-.03),(px+math.cos(a)*h*.5,py+math.sin(a)*h*.5,z+h*(.7+rnd.random()*.6))];F.append((k,k+1,k+2));ve+=[0,0,.03]
    I.add((V,F),'feuille',c,ou='vert',vent=np.array(ve))
def fleurs(I,x,y,z,c):
    for _ in range(4): a=rnd.random()*TAU;d=rnd.random()*.16;I.add(sph(.022,5,3),'uni',c,Tr(x+math.cos(a)*d,y+math.sin(a)*d,z+.09+rnd.random()*.05),ou='vert')
def sapin(I,x,y,z,h=1.5,c='#3f7048'):
    I.add(cyl(.05*h,.035*h,.3*h,6),'bois','#5d3f2c',Tr(x,y,z-.06),ou='vert');E=6
    for e in range(E):
        t=e/E;r=.34*h*(1-t*.82);zz=z+h*(.17+t*.72);n=11;of=rnd.random()*TAU;V=[(x,y,zz+h*.27*(1-t*.35))];ve=[t*.03]
        for k in range(n*2): a=k/(n*2)*TAU+of;q=r*(1 if k%2 else .64)*(.88+rnd.random()*.24);V.append((x+math.cos(a)*q,y+math.sin(a)*q,zz-(.07*h if k%2 else .02*h)));ve.append(.02+t*.04)
        F=[(0,1+k,1+(k+1)%(2*n)) for k in range(2*n)]+[(0,1+(k+1)%(2*n),1+k) for k in range(2*n)][:0];I.add((V,F),'feuille',c,ou='vert',vent=np.array(ve))
def cypres(I,x,y,z,h=1.7):
    p=[(.02,0),(.05,.05),(.17,.2),(.21,.4),(.2,.52),(.16,.65),(.13,.76),(.09,.86),(.05,.94),(.005,1)];V,F=lathe([(r*h*.8,q*h) for r,q in p],16,False);V=np.array(V);V[:,:2]*=(1+.9*(fbm(V[:,0]*14+x*7,V[:,1]*14+V[:,2]*9,3)-.5))[:,None];I.add((V,F),'feuille','#42633a',Tr(x,y,z),ou='vert',sm=True,vent=V[:,2]*.02);V=[];F=[];ve=[]
    for k in range(int(75*h)):
        a=rnd.random()*TAU;t=.06+.88*rnd.random();q=float(np.interp(t,[b for _,b in p],[b for b,_ in p]))*h*.8*1.02;o=np.array([x+math.cos(a)*q,y+math.sin(a)*q,z+t*h]);u=np.array([-math.sin(a),math.cos(a),0])*.035;d=np.array([math.cos(a)*.06,math.sin(a)*.06,.17]);e=len(V);V+=[o-u,o+u,o+d];F.append((e,e+1,e+2));ve+=[t*h*.02]*3
    I.add((V,F),'feuille','#5d8449',ou='vert',vent=np.array(ve))
def rocher(I,x,y,z,r,c,ap=.7): I.add(caillou(r,rnd.random()*50,14,9,ap),'pierre',c,Tr(x,y,z,rz=rnd.random()*6),sm=False)
# ---------- personnages ----------
PEAU=['#5a3524','#6b4029','#7d4e32','#4a2a1d']
def gens(I,x,y,z,rz,c1,c2,pose_='debout',s=1,grp='fixe',robe=None):
    robe=rnd.random()<.5 if robe is None else robe;p=PEAU[rnd.randrange(4)];M=Tr(x,y,z,rz=rz,s=s);A=lambda g,k,c,m=None,**q:I.add(g,k,c,M if m is None else M@m,sm=True,grp=grp,**q)
    if pose_=='assis': M=Tr(x,y,z-.13,rz=rz,s=s);[A(tube([(u*.05,0,.26),(u*.06,-.17,.27),(u*.06,-.2,.13)],[.042,.036,.03],7),'tissu',c2) for u in(-1,1)]
    elif robe: A(lathe([(.115,.0),(.105,.12),(.075,.3),(.066,.36)],14),'tissu',c1)
    else:
        for u in(-1,1): A(tube([(u*.04,0,0),(u*.045,-.01,.16),(u*.035,0,.33)],[.03,.034,.045],7),'tissu',c2);A(box(.05,.09,.03),'uni','#3a2620',Tr(u*.04,-.015,0))
    A(lathe([(.062,.29),(.07,.36),(.085,.47),(.082,.52),(.04,.56),(.026,.58)],12),'tissu',c1);A(sph(.058,12,9,(1,1.05,1.15)),'uni',p,Tr(0,0,.645))
    t=rnd.randrange(4)
    if t==0:A(sph(.066,10,7,(1,1,.9)),'uni','#1c1210',Tr(0,.012,.665))
    elif t==1:A(cyl(.064,.058,.06,12),'tissu',c2,Tr(0,0,.67))
    elif t==2:A(sph(.075,10,7,(1.05,1.05,.8)),'tissu',c2,Tr(0,.012,.69))
    else:A(sph(.063,10,7),'uni','#1c1210',Tr(0,.012,.665));A(sph(.035,8,6),'uni','#1c1210',Tr(0,.03,.73))
    B={'debout':[(.1,-.02,.4),(.1,-.05,.3)],'danse':[(.15,-.03,.6),(.17,-.05,.74)],'fete':[(.14,-.02,.58),(.09,-.03,.76)],'assis':[(.1,-.06,.4),(.06,-.16,.34)],'accuse':[(.12,-.08,.5),(.12,-.26,.53)]}[pose_]
    for u in(-1,1):
        b=B if not(pose_=='danse' and u<0) and not(pose_=='accuse' and u<0) else [(.13,-.05,.42),(.16,-.12,.5)] if pose_=='danse' else [(.1,-.02,.4),(.1,-.05,.3)];Q=[(u*.075,0,.51)]+[(u*q[0],q[1],q[2]) for q in b];A(tube(Q,[.03,.026,.02],7),'tissu',c1);A(sph(.024,7,5),'uni',p,Tr(*Q[-1]))
def feu_camp(I,x,y,z,r=.42):
    for k in range(11): a=k/11*TAU;I.add(caillou(.1,k,8,6,.8),'pierre','#8b7a72',Tr(x+math.cos(a)*r,y+math.sin(a)*r,z+.02))
    for k in range(6): a=k/6*TAU+.2;P=[(x+math.cos(a)*.34,y+math.sin(a)*.34,z+.02),(x-math.cos(a)*.04,y-math.sin(a)*.04,z+.38)];I.add(tube(P,[.05,.04],7),'bois','#4a2b1c')
    I.add(sph(.2,12,6,(1,1,.35)),'uni','#ff7a1c',Tr(x,y,z+.05),em=5);I.pt('feu',x,y,z+.1,s=1)
def banc(I,x,y,z,rz,l=.7): M=Tr(x,y,z,rz=rz);I.add(tube([(-l/2,0,.1),(l/2,0,.1)],.085,9),'bois','#7a5236',M)
def lanterne(I,x,y,z,h=1.05,c='#ffb050',p=3):
    I.add(cyl(.03,.022,h,7),'bois','#4b3327',Tr(x,y,z-.05));I.add(tube([(x,y,z+h-.08),(x+.13,y-.05,z+h)],.016,5),'metal','#3a2f2c');I.add(cyl(.05,.05,.1,8),'uni',c,Tr(x+.13,y-.05,z+h-.16),em=5);I.add(cyl(.075,.01,.06,8),'metal','#3a2f2c',Tr(x+.13,y-.05,z+h-.06));I.lampe(x+.13,y-.09,z+h-.22,c,p,.05);I.pt('halo',x+.13,y-.05,z+h-.11,c=c,s=.8)
def tonneau(I,x,y,z,s=1): I.add(lathe([(.1,0),(.125,.08),(.13,.14),(.125,.2),(.1,.28)],12),'bois','#8a5a38',Tr(x,y,z,s=s));[I.add(torus(.129,.007,14,4),'metal','#4a4140',Tr(x,y,z+q*s,rx=pi/2,s=s)) for q in(.09,.19)]
def caisse(I,x,y,z,s=.24,rz=0): I.add(box(s,s,s),'planche','#a87748',Tr(x,y,z,rz=rz))
def drapeau(I,x,y,z,h,c,grp='fixe'): I.add(cyl(.02,.014,h,6),'metal','#d9c9a8',Tr(x,y,z));I.add(grille(lambda u,v:(u*.42,math.sin(u*6)*.035*u,h-.04-v*.24*(1-u*.55)-u*.05),6,2),'tissu',c,Tr(x,y,z))
def ballustre(I,P,z0=.0,h=.3,c='#8a6040'):
    for a,b in zip(P,P[1:]):
        L=math.dist(a[:2],b[:2]);n=max(1,int(L/.32))
        for k in range(n+1): t=k/n;I.add(box(.045,.045,h),'bois',c,Tr(mix(a[0],b[0],t),mix(a[1],b[1],t),mix(a[2],b[2],t)+z0))
        for q in(.45,.88): I.add(tube([(a[0],a[1],a[2]+z0+h*q),(b[0],b[1],b[2]+z0+h*q)],.016,5),'bois',c)
# ---------- New World ----------
def grande_roue(I,x,y,z,rz,R=2.35):
    M=Tr(x,y,z,rz=rz);cz=R+.62;b='#f3e3cf';ro='#d8465a';A=lambda g,k,c,m=None,**q:I.add(g,k,c,M if m is None else M@m,**q)
    # socle, marches, caisse
    A(box(2.5,1.5,.14),'planche','#b27a4a',Tr(0,0,0));A(box(2.62,1.62,.07),'pierre','#a58a78',Tr(0,0,-.05));[A(box(.8,.2,.06),'planche','#b27a4a',Tr(-.1,-.8-.18*k,.06-.06*k)) for k in range(2)]
    for u in(-1,1):
        for v in(-1,1): A(tube([(u*1.05,v*.5,.1),(0,v*.33,cz)],[.06,.045],8),'metal',b,sm=True)
        for t in(.25,.5,.75):
            for v in(-1,1): w=1.05*(1-t);A(tube([(-w,v*mix(.5,.33,t),.1+t*(cz-.1)),(w,v*mix(.5,.33,t),.1+t*(cz-.1))],.022,6),'metal',b)
            A(tube([(u*1.05*(1-t),-mix(.5,.33,t),.1+t*(cz-.1)),(u*1.05*(1-t),mix(.5,.33,t),.1+t*(cz-.1))],.02,6),'metal',b)
    A(tube([(0,-.42,cz),(0,.42,cz)],.09,12),'metal','#c9973f',sm=True)
    # la roue tourne d'un bloc
    I.piv['roue']=dict(p=app(M,[(0,0,cz)])[0],rz=rz,R=R,n=12);W=lambda g,k,c,m=None,**q:A(g,k,c,Tr(0,0,cz) if m is None else Tr(0,0,cz)@m,grp='roue',**q)
    for v in(-.24,.24):
        W(torus(R,.036,72,6),'metal',b,Tr(0,v),sm=True);W(torus(R-.26,.022,60,5),'metal',ro,Tr(0,v),sm=True);W(torus(.34,.03,24,6),'metal',ro,Tr(0,v),sm=True)
        for k in range(12):
            a=k/12*TAU;d=TAU/24;c,s=math.cos,math.sin;W(tube([(.1*c(a),v*.7,.1*s(a)),(R*c(a),v,R*s(a))],.02,5),'metal',b)
            for e in(-1,1): W(tube([((R-.26)*c(a),v,(R-.26)*s(a)),(R*c(a+e*d),v,R*s(a+e*d))],.013,4),'metal',ro)
        for k in range(48): a=k/48*TAU;W(sph(.032,6,4),'uni',['#ffd27a','#ff9ac0','#9fe0ff','#ffe9b0'][k%4],Tr(R*math.cos(a),v*1.18,R*math.sin(a)),em=2.2)
        for k in range(12):
            for q in(.7,1.15,1.6): a=k/12*TAU;W(sph(.024,5,4),'uni','#ffe2a0',Tr(q*math.cos(a),v*(.7+.3*q/R)*1.12,q*math.sin(a)),em=2.2)
        W(lathe([(.18,0),(.2,.03),(.05,.09)],20),'metal','#c9973f',Tr(0,v*1.3,0,rx=pi/2 if v<0 else -pi/2),sm=True)
    for k in range(12): a=k/12*TAU;W(tube([(R*math.cos(a),-.27,R*math.sin(a)),(R*math.cos(a),.27,R*math.sin(a))],.018,5),'metal','#c9973f')
    CO=['#e8475f','#2f9fb8','#f0a531','#7d57b5']
    for k in range(12): # nacelles : modèles au repos à leur place, chacune son groupe
        a=k/12*TAU;q=Tr(R*math.cos(a),0,cz+R*math.sin(a));c=CO[k%4];g=f'n{k}';D=lambda f,kd,cc,m=None,**z:A(f,kd,cc,q if m is None else q@m,grp=g,**z);D(lathe([(.05,-.46),(.15,-.43),(.19,-.33),(.2,-.24),(.185,-.24),(.17,-.33),(.12,-.4)],14),'metal',c,sm=True);D(lathe([(.23,-.06),(.225,-.035),(.12,.03),(.02,.06)],14),'metal',c,sm=True);D(lathe([(.235,-.075),(.235,-.055)],14,False),'metal','#fff0d8');[D(tube([(.17*math.cos(e),.17*math.sin(e),-.25),(.17*math.cos(e),.17*math.sin(e),-.05)],.011,4),'metal','#fff0d8') for e in(.8,2.35,3.9,5.5)];D(sph(.035,6,5),'uni','#ffe2a0',Tr(0,0,-.09),em=3)
        if k%2: D(sph(.045,8,6),'uni',PEAU[k%4],Tr(.05,0,-.18),sm=True);D(sph(.07,8,6,(1,1,1.2)),'tissu',CO[(k+2)%4],Tr(.05,0,-.29),sm=True)
    A(box(.42,.42,.62),'planche','#e8c58e',Tr(-1.75,-.55,-.05));A(ext([(-.32,0),(.32,0),(0,.26)],.6),'tissu',ro,Tr(-1.75,-.55,.57));A(box(.26,.02,.2),'uni','#ffcf7a',Tr(-1.75,-.77,.24),em=2)
def chaises(I,x,y,z):
    M=Tr(x,y,z);A=lambda g,k,c,m=None,**q:I.add(g,k,c,M if m is None else M@m,**q);A(cyl(.75,.8,.1,24),'planche','#b27a4a');A(cyl(.13,.1,2.0,16,.1),'metal','#f3e3cf',sm=True);[A(torus(.125-.004*k,.012,16,4),'metal','#d8465a',Tr(0,0,.35+.3*k,rx=pi/2)) for k in range(5)];I.piv['manege']=dict(p=(x,y,z),rz=0);n=20
    for k in range(n): a0,a1=k/n*TAU,(k+1)/n*TAU;c='#e8475f' if k%2 else '#fff0d8';P=[(0,0,2.55),(.62,0,2.28),(1.0,0,2.2),(1.0,0,2.02)];V=[(r*math.cos(a),r*math.sin(a),h) for r,_,h in P for a in(a0,a1)];A((V,[(0,2,3),(2,4,5,3),(4,6,7,5)]),'tissu',c,grp='manege');A(sph(.026,6,4),'uni','#ffe2a0',Tr(1.02*math.cos(a0),1.02*math.sin(a0),2.02),em=2.5,grp='manege')
    A(cyl(.98,.98,.02,20,2.03),'planche','#c98d55',grp='manege');A(sph(.07,10,7),'metal','#e0b050',Tr(0,0,2.6),grp='manege',sm=True)
    for k in range(9):
        a=k/9*TAU;c,s=math.cos(a),math.sin(a);p0=(.88*c,.88*s,2.03);p1=(1.28*c,1.28*s,.92);[A(tube([(p0[0]-s*e,p0[1]+c*e,p0[2]),(p1[0]-s*e,p1[1]+c*e,p1[2])],.007,3),'metal','#e8d9c0',grp='manege') for e in(-.06,.06)];m=Tr(*p1,rz=a+pi/2);A(box(.17,.14,.025),'uni',['#2f9fb8','#f0a531','#7d57b5'][k%3],m,grp='manege');A(box(.17,.025,.14),'uni',['#2f9fb8','#f0a531','#7d57b5'][k%3],m@Tr(0,.07,0),grp='manege')
        if k%4!=3: A(sph(.065,8,6,(1,.9,1.35)),'tissu',['#f0a531','#e8475f','#58a86a'][k%3],m@Tr(0,0,.12),grp='manege',sm=True);A(sph(.043,8,6),'uni',PEAU[k%4],m@Tr(0,0,.25),grp='manege',sm=True);A(tube([(0,-.03,.03),(0,-.15,.02),(0,-.19,-.1)],.03,5),'tissu','#3f5f8f',m,grp='manege')
def chapiteau(I,x,y,z,r,h,c1,c2='#fff0d8',rz=0,n=16,dr=None):
    M=Tr(x,y,z,rz=rz);A=lambda g,k,c,m=None,**q:I.add(g,k,c,M if m is None else M@m,**q)
    for k in range(n):
        a0,a1=k/n*TAU,(k+1)/n*TAU;c=c1 if k%2 else c2;P=[(.02,h*1.75),(r*.3,h*1.42),(r*.68,h*1.16),(r*1.12,h)]
        def f(u,v): i=min(2,int(v*3));t=v*3-i;R=mix(P[i][0],P[i+1][0],t);Z=mix(P[i][1],P[i+1][1],t);a=mix(a0,a1,u);return (R*math.cos(a),R*math.sin(a),Z)
        A(grille(f,2,6),'tissu',c,sm=True);e=[(r*1.12*math.cos(a),r*1.12*math.sin(a)) for a in(a0,(a0+a1)/2,a1)];A(([(*e[0],h),(*e[1],h),(*e[2],h),(*e[2],h-.1*r),(*e[1],h-.24*r),(*e[0],h-.1*r)],[(0,1,4,5),(1,2,3,4)]),'tissu',c)
        am=(a0+a1)/2;ouv=abs(((am+pi/2+pi)%TAU)-pi)<.45
        if not ouv: A(grille(lambda u,v:(r*(1+.03*math.sin(u*TAU*2))*math.cos(mix(a0,a1,u)),r*(1+.03*math.sin(u*TAU*2))*math.sin(mix(a0,a1,u)),v*h),4,1),'tissu',c,sm=True)
    A(cyl(r*.96,r*.96,.02,n),'tissu','#c9985a',Tr(0,0,.04));I.lampe(x,y,z+h*.75,'#ffb060',6,.15);I.pt('halo',*app(M,[(0,-r*.95,h*.45)])[0],c='#ffb86a',s=r*2.1);drapeau(I,x,y,z+h*1.72,h*.55,dr or c1)
def etal(I,x,y,z,rz,c):
    M=Tr(x,y,z,rz=rz);A=lambda g,k,cc,m=None,**q:I.add(g,k,cc,M if m is None else M@m,**q);A(box(1.0,.5,.36),'planche','#a8713f');A(box(1.08,.6,.04,.36),'planche','#d9a868');[A(box(.05,.05,1.05),'bois','#7a5236',Tr(u*.48,v*.25,0)) for u in(-1,1) for v in(-1,1)]
    for k in range(8): x0=-.6+k*.15;A(([(x0,.32,1.16),(x0+.15,.32,1.16),(x0+.15,-.48,.9),(x0,-.48,.9),(x0,-.48,.8),(x0+.075,-.48,.77),(x0+.15,-.48,.8)],[(0,1,2,3),(3,2,6,5,4)]),'tissu',c if k%2 else '#fff0d8')
    for k in range(9): A(sph(.05,7,5),'uni',['#f08a24','#e8475f','#a7c83f'][k//3],Tr(-.38+.09*k,-.1+.08*(k%2),.44),sm=True)
    I.lampe(x,y,z+.85,'#ffb870',2.5,.05);[A(sph(.03,6,4),'uni','#ffe2a0',Tr(-.4+.2*k,-.44,.76),em=3) for k in range(5)]
def scene(I,x,y,z,rz):
    M=Tr(x,y,z,rz=rz);A=lambda g,k,c,m=None,**q:I.add(g,k,c,M if m is None else M@m,**q);A(box(2.4,1.3,.32),'planche','#9a6238');[A(tube([(u*1.12,.55,.3),(u*1.12,.55,1.75)],.04,6),'metal','#e8d9c0') for u in(-1,1)];A(tube([(-1.2,.55,1.75),(1.2,.55,1.75)],.04,6),'metal','#e8d9c0');A(grille(lambda u,v:(mix(-1.1,1.1,u),.57+.03*math.sin(u*40),mix(.32,1.72,v)),40,1),'tissu','#6a3f8f',sm=True)
    for k in range(9): a=pi*k/8;A(ext([(0,0),(.95*math.cos(a-.13),.95*math.sin(a-.13)),(.95*math.cos(a+.13),.95*math.sin(a+.13))],.02),'uni',['#ff6f91','#ffc75f','#4fc3d9'][k%3],Tr(0,.5,.42),em=.7)
    for u in(-1,1): A(box(.36,.32,.85),'uni','#2c2230',Tr(u*1.0,.1,.32));[A(lathe([(.12,0),(.1,.02),(.03,.0)],14),'metal','#8a7f8c',Tr(u*1.0,-.065,.55+.38*k,rx=pi/2),sm=True) for k in range(2)]
    A(box(.8,.32,.42),'planche','#e8475f',Tr(0,-.05,.32));[A(cyl(.12,.12,.025,16),'metal','#1f1a24',Tr(u*.2,-.05,.74)) for u in(-1,1)];p=app(M,[(0,.2,.32)])[0];gens(I,*p,rz,'#ffc75f','#34406f','fete',1.05);[A(sph(.05,8,6),'uni',c,Tr(q,.5,1.68),em=5) for q,c in((-.8,'#ff6fb0'),(-.27,'#ffd070'),(.27,'#6fd0ff'),(.8,'#c08aff'))]
    for q,c in((-.7,'#ff5fa8'),(.7,'#5fc0ff')): l=app(M,[(q,-.1,1.55)])[0];I.lampe(*l,c,9,.08);I.pt('halo',*l,c=c,s=1.5)
def pirogue(I,x,y,z,rz,grp='fixe',c=('#e8475f','#f0c040','#2f9fb8')):
    M=Tr(x,y,z,rz=rz);L=1.5
    def coque(u,v): t=u*2-1;w=.24*(1-abs(t)**2.4);a=(v*2-1);return (t*L,a*w*(1-.0*abs(a)),.05+.42*abs(t)**3+ (abs(a)**1.6)*.26)
    V,F=grille(coque,22,8);V=np.array(V);I.add((V,F),'planche',c[0],M,sm=True,grp=grp,vers=(0,0,-1));W=V.copy();W[:,2]+=.03;W[:,1]*=.86;I.add((W,[f[::-1] for f in F]),'bois','#b98a58',M,sm=True,grp=grp,vers=(0,0,1))
    for s in(-1,1): P=[(t*L,s*.24*(1-abs(t)**2.4),.31+.42*abs(t)**3) for t in np.linspace(-1,1,17)];I.add(tube(P,.02,5),'uni',c[1],M,grp=grp);I.add(tube([(a,b*1.0,q-.09) for a,b,q in P[1:-1]],.022,5),'uni',c[2],M,grp=grp)
    [I.add(box(.1,.4,.03),'bois','#d0a26a',M@Tr(q,0,.22),grp=grp) for q in(-.6,0,.6)]
def parasol(I,x,y,z,c):
    I.add(cyl(.018,.018,.78,6),'bois','#f0dcc0',Tr(x,y,z,rx=.12));n=12
    for k in range(n): a0,a1=k/n*TAU,(k+1)/n*TAU;I.add(([(0,0,.82),(.24*math.cos(a0),.24*math.sin(a0),.76),(.24*math.cos(a1),.24*math.sin(a1),.76),(.46*math.cos(a1),.46*math.sin(a1),.62),(.46*math.cos(a0),.46*math.sin(a0),.62)],[(0,1,2),(1,4,3,2)]),'tissu',c if k%2 else '#fff0d8',Tr(x,y,z,rx=.12))
    I.add(box(.26,.62,.05),'tissu',c,Tr(x+.45,y,z+.03,rz=.2))
def ponton(I,x,y,z,rz,L=3.2):
    M=Tr(x,y,z,rz=rz);n=int(L/.16)
    for k in range(n): I.add(box(.8,.14,.04),'bois',['#b5804f','#a06d42','#c08d5a'][k%3],M@Tr((rnd.random()-.5)*.03,-k*.16,(rnd.random()-.5)*.012,rz=(rnd.random()-.5)*.03))
    for k in range(5):
        for u in(-1,1): I.add(cyl(.05,.045,1.15,7,-.9),'bois','#6f4a30',M@Tr(u*.42,-k*L/4.3,.2))
# ---------- Showdown ----------
PI='#d9ab7c'
def colonne(I,x,y,z,h,c=PI,casse=False,r=.2):
    M=Tr(x,y,z);A=lambda g,k,cc,m=None,**q:I.add(g,k,cc,M if m is None else M@m,**q);A(box(r*3,r*3,.1),'pierre',c);A(lathe([(r*1.35,.1),(r*1.4,.15),(r*1.15,.2)],18),'pierre',c,sm=True);n=18;V=[];F=[];K=10
    for k in range(K+1):
        for i in range(n*2): a=i/(n*2)*TAU;q=r*(1-.12*k/K)*(1 if i%2 else .9);V.append((q*math.cos(a),q*math.sin(a),.2+(h-.4)*k/K+(.22*math.sin(a*2+x*5)+.1*math.sin(a*5) if casse and k==K else 0)))
    for k in range(K):
        for i in range(n*2): F.append((k*n*2+i,k*n*2+(i+1)%(n*2),(k+1)*n*2+(i+1)%(n*2),(k+1)*n*2+i))
    F.append(tuple(K*n*2+i for i in range(n*2)));A((V,F),'pierre',c)
    if not casse: A(lathe([(r*.9,h-.2),(r*1.3,h-.12),(r*1.35,h-.08)],18),'pierre',c,sm=True);A(box(r*3.1,r*3.1,.1,h-.09),'pierre',c)
def arcade(I,R,a,da,z,h,ep=.42,c=PI,hn=0):
    """une travée de mur percée d'une arche, posée sur un cercle"""
    M=Tr(R*math.cos(a),R*math.sin(a),z,rz=a-pi/2);w=2*R*math.tan(da/2)*1.02;l=w*.31;k=h*.5;n=12;P=[(-w/2,0),(-l,0),(-l,k)]+[(l*math.cos(pi-pi*i/n),k+l*1.1*math.sin(pi*i/n)) for i in range(1,n)]+[(l,k),(l,0),(w/2,0)];haut=[(w/2,h-hn*rnd.random()),(w/4,h-hn*rnd.random()*1.5),(0,h-hn*rnd.random()),(-w/4,h-hn*rnd.random()*1.5),(-w/2,h-hn*rnd.random())] if hn else [(w/2,h),(-w/2,h)];haut=[(a_,max(b_,k+l*1.1+.14)) for a_,b_ in haut];I.add(ext(P+haut,ep),'bloc',c,M)
    for i in range(9): b=pi*(i+.5)/9;I.add(box(.13,ep+.06,.16),'pierre','#e8c294',M@Tr(math.cos(b)*(l+.06),0,k+math.sin(b)*(l*1.1+.06),ry=pi/2-b)@Tr(0,0,-.08))
    if not hn: I.add(box(w*1.03,ep+.12,.09,h),'pierre','#e8c294',M)
def brasero(I,x,y,z,c,cl):
    M=Tr(x,y,z);I.add(cyl(.26,.22,.12,8),'pierre',PI,M);I.add(lathe([(.13,.12),(.09,.3),(.075,.62),(.11,.74)],12),'metal','#4a3a3c',M,sm=True);I.add(lathe([(.1,.72),(.25,.82),(.31,.96),(.33,1.0),(.29,1.0),(.2,.9),(.02,.88)],18,False),'metal','#5a4644',M,sm=True);[I.add(ext([(-.03,0),(.03,0),(0,.13)],.02),'metal','#5a4644',M@Tr(.31*math.cos(a),.31*math.sin(a),1.0,rz=a+pi/2)) for a in np.arange(8)/8*TAU];I.add(sph(.24,12,6,(1,1,.4)),'uni',c,M@Tr(0,0,.93),em=6);I.lampe(x,y,z+1.35,c,16,.12);I.pt('feu',x,y,z+.98,s=.85,c=1 if cl else 0)
def banniere(I,x,y,z,rz,c,h=1.7,w=.62):
    M=Tr(x,y,z,rz=rz);I.add(tube([(-w*.62,0,h),(w*.62,0,h)],.025,6),'metal','#c9973f',M);f=lambda u,v:(mix(-w/2,w/2,u),.05*math.sin(u*9+v*3)*(.3+v),h-v*h*.92-(.14*(1-abs(u*2-1)) if v>.99 else 0));I.add(grille(f,14,12),'tissu',c,M,sm=True);I.add(ext([(-.11,0),(0,-.17),(.11,0),(0,.17)],.03),'uni','#ffe6b8',M@Tr(0,-.05,h*.6))
def guerrier(I,x,y,z,rz,s,cl,cap,grp,arme=True,geant=False):
    M=Tr(x,y,z,rz=rz,s=s);k=lambda a,b:(PI if geant else b) and ('pierre' if geant else a);col=lambda c:PI if geant else c;A=lambda g,kd,c,m=None,gp=grp,**q:I.add(g,'pierre' if geant else kd,col(c),M if m is None else M@m,grp=gp,**{'sm':True,**q});ac='#8b8f9c';fo='#3a2a34';cu='#6b4230'
    # avant = +x du guerrier
    for u,a in((-1,.12),(1,-.1)): A(tube([(a*.3,u*.07,.46),(a+.05,u*.09,.25),(a,u*.095,.05)],[.075,.06,.045],10),'tissu',fo);A(lathe([(.06,.04),(.065,.1),(.07,.2),(.058,.25)],12),'metal',ac,Tr(a+.01,u*.095,0));A(sph(.06,10,7,(1.5,.85,.6)),'metal',ac,Tr(a+.035,u*.095,.035));A(sph(.052,9,6),'metal',cl,Tr(a+.085,u*.09,.26))
    A(lathe([(.17,.32),(.15,.42),(.115,.5)],18),'tissu',cl);[A(ext([(-.05,0),(.05,0),(.04,-.2),(-.04,-.2)],.02),'metal',ac,Tr(.135*math.cos(b),.135*math.sin(b),.5,rz=b+pi/2,rx=.18),sm=False) for b in np.arange(8)/8*TAU]
    A(lathe([(.11,.48),(.12,.54),(.16,.68),(.17,.76),(.13,.83),(.06,.86)],20),'metal',cl if not geant else PI,Tr(0,0,0,s=(.82,1.08,1)));A(torus(.118,.018,20,6),'uni',cu,Tr(0,0,.51,rx=pi/2,s=(1,1,1)));A(ext([(-.06,-.06),(.06,-.06),(.06,.05),(0,.09),(-.06,.05)],.03),'metal','#e0b050',Tr(.135,0,.68,rz=pi/2),sm=False)
    for u in(-1,1): A(lathe([(.105,-.03),(.11,.02),(.08,.08),(.01,.105)],14),'metal',ac,Tr(0,u*.2,.77,rx=-u*.35));A(torus(.105,.012,16,5),'metal','#e0b050',Tr(0,u*.2,.745,rx=pi/2-u*.35))
    A(lathe([(.05,.84),(.085,.88),(.098,.96),(.092,1.03),(.055,1.085),(.005,1.1)],16),'metal',ac);A(box(.03,.15,.028),'uni','#140c12',Tr(.085,0,.965),sm=False);A(box(.05,.022,.12),'metal','#e0b050',Tr(.088,0,.9),sm=False);A(ext([(-.13,.0),(-.15,.09),(-.06,.17),(.05,.16),(.09,.08),(.02,.1),(-.07,.06)],.035),'tissu',cl,Tr(0,0,1.0),sm=False)
    if not geant:
        def cape(u,v): a=mix(-1,1,u);p=v**1.1;return (-.1-.42*p-.05*math.cos(a*8)*p-.03*(1-abs(a)),a*(.17+.2*p),.82-.72*p+.05*math.sin(a*5+1)*p)
        A(grille(cape,16,10),'tissu',cap)
    g2=grp if geant or not arme else grp+'b'
    if not geant: I.piv[g2]=dict(p=app(M,[(0,-.2,.76)])[0],rz=rz)
    if geant:
        for u in(-1,1): A(tube([(0,u*.21,.76),(.06,u*.24,.6),(.17,u*.05,.5)],[.055,.05,.045],10),'metal',ac)
        A(ext([(-.045,.62),(.045,.62),(.04,-.42),(0,-.5),(-.04,-.42)],.03),'metal',ac,Tr(.2,0,.0+.02,rz=pi/2)@Tr(0,0,-.0+.5),sm=False);A(box(.05,.3,.05),'metal','#e0b050',Tr(.2,0,.52),sm=False)
    else:
        A(tube([(0,-.21,.76),(.12,-.25,.62),(.3,-.17,.7)],[.055,.048,.042],10),'tissu',fo,gp=g2);A(lathe([(.05,0),(.058,.1),(.045,.15)],10),'metal',ac,Tr(.15,-.24,.635,ry=1.05,rz=.4),gp=g2);A(sph(.05,8,6),'uni',cu,Tr(.31,-.165,.705),gp=g2);e=Tr(.31,-.165,.7,ry=.25);A(ext([(-.034,.1),(.034,.1),(.028,.86),(0,.98),(-.028,.86)],.016),'metal','#f2ede6',e@Tr(0,0,0),gp=g2,sm=False,em=.35);A(box(.24,.05,.045,.06),'metal','#e0b050',e,gp=g2,sm=False);A(cyl(.02,.02,.16,8,-.1),'uni',cu,e,gp=g2);A(sph(.032,8,6),'metal','#e0b050',e@Tr(0,0,-.11),gp=g2)
        A(tube([(0,.21,.76),(.1,.27,.6),(.24,.2,.6)],[.055,.048,.042],10),'tissu',fo);b=Tr(.3,.17,.6,rz=0,ry=pi/2);A(lathe([(.24,0),(.235,.03),(.14,.07),(.06,.085),(.055,.12),(.005,.13)],22),'metal',cl,b);A(torus(.235,.018,24,6),'metal','#e0b050',Tr(.31,.17,.6,rz=pi/2))
# ---------- Full Moon ----------
def toit(I,M,w,d,h,c,deb=.16,ep=.07,kind='tuile'):
    p=math.hypot(w/2+deb,h*(1+deb/(w/2)));L=d+2*deb;zb=-h*deb/(w/2)
    for u in(-1,1):
        n=2;V=[(u*(w/2+deb),-L/2,zb),(u*(w/2+deb),L/2,zb),(0,L/2,h),(0,-L/2,h)];lc=[(0,0,0),(L,0,0),(L,p,0),(0,p,0)];e=np.array([u*h,0,w/2])/math.hypot(h,w/2)*ep;V2=[tuple(np.array(v)+e) for v in V];F=[(0,1,2,3) if u<0 else (3,2,1,0)];o=[(4,5,6,7) if u>0 else (7,6,5,4)];A=V+V2;I.add(([tuple(np.array(v)+e*1.12) for v in V],[(0,1,2,3) if u>0 else (3,2,1,0)]),kind,c,M,lc=lc);I.add((A,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]),'bois','#7a5038',M)
    I.add(tube([(0,-L/2,h+ep),(0,L/2,h+ep)],.045,7),'uni',c,M,sm=True)
def fenetre(I,M,w=.2,h=.26,vol=None,fl=False):
    I.add(box(w+.07,.05,h+.07,-.035),'bois','#6b4530',M);I.add(box(w,.02,h),'uni','#ffbe5c',M@Tr(0,-.03,0),em=2.6);[I.add(box(*a),'bois','#6b4530',M@Tr(b,-.045,z)) for a,b,z in(((.018,.02,h),0,0),((w,.02,.018),0,h*.5))]
    if vol: [I.add(box(w*.5,.025,h+.04,-.02),'planche',vol,M@Tr(u*(w*.78+.03),-.02,0)) for u in(-1,1)]
    if fl: I.add(box(w+.1,.09,.06,-.1),'bois','#8a5a3a',M@Tr(0,-.06,0));[I.add(sph(.03,6,4),'uni',['#e8475f','#ffcf5a','#ff8fb0'][k%3],M@Tr(-w/2+w*k/5,-.07+.02*(k%2),-.02)) for k in range(6)]
def maison(I,x,y,z,rz,w,d,h,mur,to,et=True,ch=1,volet='#4f7f7a'):
    M=Tr(x,y,z-.06,rz=rz);A=lambda g,k,c,m=None,**q:I.add(g,k,c,M if m is None else M@m,**q);b='#5d3c2a';sb=.2;A(box(w+.06,d+.06,sb,-.2),'bloc','#a08d82');A(box(w+.06,d+.06,sb),'bloc','#a08d82');h1=h*.55 if et else h;A(box(w,d,h1-sb+.0,sb),'crepi',mur);zt=h1;w2,d2=w,d
    if et: w2,d2=w+.16,d+.16;A(box(w2+.02,d2+.02,.07,h1-.035),'bois',b);A(box(w2,d2,h-h1,h1),'crepi',mur);[A(box(.05,.1,.05),'bois',b,Tr(q,-d/2-.05,h1-.09)) for q in np.linspace(-w/2+.05,w/2-.05,6)]
    H=w2*.62
    def pans(z0,z1,W,D):
        for u in(-1,1):
            for v in(-1,1): A(box(.07,.07,z1-z0,z0),'bois',b,Tr(u*W/2,v*D/2))
        for v in(-1,1): A(box(W,.05,.06,z1-.06),'bois',b,Tr(0,v*D/2)),A(box(.05,D,.06,z1-.06),'bois',b,Tr(v*W/2,0))
        for u in(-1,1): e=z1-z0;A(tube([(u*W*.49,-D/2-.004,z0+.03),(u*W*.3,-D/2-.004,z1-.05)],.028,4),'bois',b);A(tube([(u*W/2,-D*.45,z0+.03),(u*W/2,D*.0,z1-.05)],.028,4),'bois',b)
    pans(h1 if et else sb,h,w2,d2)
    if et: pans(sb,h1,w,d)
    A(ext([(-w2/2,0),(w2/2,0),(0,H)],d2),'crepi',mur,Tr(0,0,h));[A(tube([(a,-d2/2-.01,h+p),(c,-d2/2-.01,h+q)],.03,4),'bois',b) for a,p,c,q in((0,0,0,H-.05),(-w2*.27,0,0,H*.55),(w2*.27,0,0,H*.55),(-w2*.25,H*.48,w2*.25,H*.48))];toit(I,M@Tr(0,0,h),w2,d2,H,to)
    # porte, fenêtres, lucarne
    A(box(.3,.06,.5),'bois',b,Tr(0,-d/2-.01,.0));A(box(.24,.05,.46),'planche','#8a4a34',Tr(0,-d/2-.03,.0));A(sph(.018,6,4),'metal','#e0b050',Tr(.07,-d/2-.07,.23));A(box(.36,.18,.07,-.05),'pierre','#a08d82',Tr(0,-d/2-.12,0))
    F=[(-w*.33,-d/2,.36),(w*.33,-d/2,.36)] if h1>.62 else []
    for a,q,e in F: fenetre(I,M@Tr(a,q-.01,e-.06),.15,.19)
    if et: [fenetre(I,M@Tr(a,-d2/2-.01,h1+(h-h1)*.27),.19,.24,volet,True) for a in(-w2*.24,w2*.24)]
    fenetre(I,M@Tr(0,-d2/2-.02,h+H*.18),.14,.16);[fenetre(I,M@Tr(u*(w2/2+.01),-d*.02,(h1 if et else sb)+.14,rz=u*pi/2),.17,.22) for u in(-1,1)]
    if ch: cx=w2*.27;zc=h+H*(1-cx/(w2/2));A(box(.2,.2,.62,-.2),'brique','#a8604a',Tr(cx,d*.22,zc));A(box(.26,.26,.05,.42),'pierre','#a08d82',Tr(cx,d*.22,zc));I.pt('fumee',*app(M,[(cx,d*.22,zc+.5)])[0])
    p=app(M,[(0,-d/2-.45,.5)])[0];I.lampe(*p,'#ffa850',2.6,.1);I.pt('halo',*app(M,[(0,-d2/2-.1,h1+.1)])[0],c='#ffae55',s=1.5)
def eglise(I,x,y,z,rz):
    M=Tr(x,y,z-.1,rz=rz);A=lambda g,k,c,m=None,**q:I.add(g,k,c,M if m is None else M@m,**q);c='#d8c0a4'
    A(box(1.25,1.9,1.25),'bloc',c,Tr(0,1.05,0));A(ext([(-.625,0),(.625,0),(0,.85)],1.9),'bloc',c,Tr(0,1.05,1.25));toit(I,M@Tr(0,1.05,1.25),1.25,1.9,.85,'#7a4152',.12)
    [A(box(.16,.22,.95),'bloc',c,Tr(u*.7,.45+.6*k,0)) for u in(-1,1) for k in range(3)]
    A(box(.86,.86,2.75),'bloc',c);A(box(.98,.98,.1,-.02),'pierre','#a08d82');[A(box(.98,.98,.09,q),'pierre','#b5a08a') for q in(1.3,2.72)];[A(box(.17,.17,2.7),'bloc','#c4ab90',Tr(u*.42,v*.42)) for u in(-1,1) for v in(-1,1)]
    P=[(-.13,0),(-.13,.42)]+[(.13*math.cos(pi-pi*i/8),.42+.17*math.sin(pi*i/8)) for i in range(1,8)]+[(.13,.42),(.13,0)]
    for r in range(4): m=Tr(rz=r*pi/2);A(ext(P,.03),'uni','#ffb850',m@Tr(0,-.435,2.0),em=2.4);A(ext([(a*1.35,b*1.12-.03) for a,b in P],.03),'pierre','#8f7c6e',m@Tr(0,-.425,2.0));[A(box(.02,.02,.56),'bois','#4a3228',m@Tr(q,-.455,2.0)) for q in(-.045,.045)]
    A(lathe([(.23,0),(.23,.03),(.0001,.035)],28),'uni','#fff0cf',Tr(0,-.43,1.66,rx=pi/2),em=.6);A(torus(.235,.025,28,5),'metal','#e0b050',Tr(0,-.45,1.66));A(tube([(0,-.475,1.66),(0,-.475,1.83)],.012,4),'uni','#2a1a20');A(tube([(0,-.475,1.66),(.1,-.475,1.7)],.012,4),'uni','#2a1a20')
    A(ext([(-.2,0),(-.2,.5),(-.1,.68),(0,.74),(.1,.68),(.2,.5),(.2,0)],.06),'planche','#7a4030',Tr(0,-.44,.0));A(lathe([(.28,0),(.255,.04),(.25,.05),(.255,.06)],3,False),'pierre',c)
    # flèche octogonale
    n=8;hs=1.75;V=[(.56*math.cos(TAU*(i+.5)/n),.56*math.sin(TAU*(i+.5)/n),2.8) for i in range(n)]+[(0,0,2.8+hs)]
    for i in range(n): a,b=V[i],V[(i+1)%n];l=math.dist(a,b);s=math.hypot(hs,.52);A(([a,b,V[n]],[(0,1,2)]),'tuile','#8f3f4a',lc=[(0,0,0),(l,0,0),(l/2,s,0)])
    A(tube([(0,0,4.5),(0,0,4.95)],.018,5),'metal','#e0b050');A(tube([(-.1,0,4.8),(.1,0,4.8)],.015,5),'metal','#e0b050');A(sph(.045,8,6),'metal','#e0b050',Tr(0,0,4.56));p=app(M,[(0,-.9,2.2)])[0];I.lampe(*p,'#ffb050',5,.15);I.pt('halo',*app(M,[(0,-.5,2.25)])[0],c='#ffb050',s=1.6)
def puits(I,x,y,z):
    M=Tr(x,y,z,rz=.5);A=lambda g,k,c,m=None,**q:I.add(g,k,c,M if m is None else M@m,**q);A(lathe([(.3,-.1),(.3,.3),(.33,.3),(.33,.36),(.2,.36),(.2,.1),(.001,.1)],18,False),'bloc','#a89688');[A(box(.06,.06,.85),'bois','#6b4530',Tr(u*.28,0,0)) for u in(-1,1)];A(tube([(-.3,0,.7),(.3,0,.7)],.03,7),'bois','#8a5a3a');toit(I,M@Tr(0,0,.84,rz=pi/2),.6,.66,.26,'#b5533a',.08,.04);A(cyl(.055,.065,.1,9),'bois','#9a6a42',Tr(.05,0,.48));A(tube([(.05,0,.58),(.05,0,.7)],.008,4),'uni','#d9b98a')
def moulin(I,x,y,z,rz):
    M=Tr(x,y,z-.1,rz=rz);A=lambda g,k,c,m=None,**q:I.add(g,k,c,M if m is None else M@m,**q);A(cyl(.72,.66,.55,14),'bloc','#a89688');A(lathe([(.62,.5),(.44,2.1)],14),'crepi','#efdcc0',sm=True);A(torus(.7,.05,20,6),'bois','#7a5038',Tr(0,0,.56,rx=pi/2));V=lathe([(.56,2.05),(.5,2.3),(.28,2.62),(.02,2.8)],16)
    A(V,'chaume','#a8713f',sm=True);[fenetre(I,M@Tr(0,-.56+.09*k,1.0+.5*k),.16,.2) for k in range(2)];A(box(.28,.1,.5),'planche','#8a4a34',Tr(0,-.68,0));A(tube([(0,-.3,2.2),(0,-.78,2.26)],.055,8),'bois','#5d3c2a');I.piv['ailes']=dict(p=app(M,[(0,-.8,2.26)])[0],rz=rz);A(sph(.09,10,7),'bois','#5d3c2a',Tr(0,-.8,2.26),grp='ailes')
    for k in range(4):
        m=Tr(0,-.8,2.26,ry=k*pi/2+.35);A(box(.045,.04,1.5),'bois','#5d3c2a',m,grp='ailes');A(grille(lambda u,v:(mix(.02,.34,u),-.0-.05*u,mix(.32,1.46,v)),3,8),'tissu','#f7e6c8',m,grp='ailes');[A(box(.34,.025,.02),'bois','#6b4530',m@Tr(.18,-.02,.32+.19*q),grp='ailes') for q in range(7)];A(box(.02,.025,1.16,.32),'bois','#6b4530',m@Tr(.34,-.05,0),grp='ailes')
    I.pt('halo',*app(M,[(0,-.62,1.1)])[0],c='#ffae55',s=1.1)
def loup(I,x,y,z,rz,s):
    """le loup : formes simples fondues ensemble puis lissées"""
    T=[tube([(-.62,0,.78),(-.3,0,.8),(.05,0,.8),(.38,0,.86)],[.17,.17,.21,.25],14),sph(.25,14,10,(1.1,.9,1.1)),sph(.2,14,10,(1.1,.9,1.05)),tube([(.42,0,.92),(.58,0,1.14),(.66,0,1.36)],[.21,.17,.125],14),tube([(.63,0,1.34),(.72,0,1.5),(.82,0,1.68)],[.125,.1,.05],12),sph(.125,12,9,(1.05,.95,1.0)),tube([(.7,0,1.36),(.86,0,1.55)],[.06,.032],8)];O=[None,Tr(.4,0,.86),Tr(-.6,0,.76),None,None,Tr(.65,0,1.4),None]
    for u in(-1,1):
        T+=[tube([(.44,u*.13,.8),(.42,u*.14,.42),(.45,u*.14,.06)],[.11,.062,.05],10),sph(.07,9,6,(1.5,.9,.6)),tube([(-.62,u*.13,.76),(-.5,u*.15,.5),(-.72,u*.15,.3),(-.67,u*.15,.05)],[.15,.1,.055,.048],10),sph(.068,9,6,(1.5,.9,.6)),lathe([(.055,0),(.035,.09),(.004,.19)],7)];O+=[None,Tr(.5,u*.14,.04),None,Tr(-.62,u*.15,.04),Tr(.53,u*.085,1.46,ry=-.95,rx=-u*.25)]
    T.append(tube([(-.74,0,.86),(-.95,0,.72),(-1.08,0,.46),(-1.06,0,.24)],[.07,.115,.1,.015],10));O.append(None);V=[];F=[];k=0
    for g,o in zip(T,O): W=np.asarray(g[0],float) if o is None else app(o,g[0]);V.append(W);F+=[tuple(i+k for i in q) for q in g[1]];k+=len(W)
    me=bpy.data.meshes.new('l');me.from_pydata(np.concatenate(V).tolist(),[],F);o=bpy.data.objects.new('l',me);bpy.context.scene.collection.objects.link(o);actif(o)
    for n,t,a in(('r','REMESH',dict(mode='VOXEL',voxel_size=.022)),('s','SMOOTH',dict(factor=.6,iterations=9)),('d','DECIMATE',dict(ratio=.22))):
        m=o.modifiers.new(n,t);[setattr(m,q,w) for q,w in a.items()];bpy.ops.object.modifier_apply(modifier=n)
    v=[tuple(q.co) for q in o.data.vertices];f=[tuple(q.vertices) for q in o.data.polygons];bpy.data.objects.remove(o);I.add((v,f),'tissu','#4a3f52',Tr(x,y,z,rz=rz,s=s),sm=True)
def cloture(I,P,H): 
    for (a,b),(c,d) in zip(P,P[1:]):
        L=math.dist((a,b),(c,d));n=max(1,int(L/.2))
        for k in range(n+1): t=k/n;x,z=mix(a,c,t),mix(b,d,t);I.add(box(.06,.03,.32+.05*rnd.random()),'bois','#a07a58',Tr(x,-z,float(H(x,z))-.04,rz=-math.atan2(d-b,c-a),ry=(rnd.random()-.5)*.1))
        for q in(.12,.24): I.add(tube([(a,-b,float(H(a,b))+q),(c,-d,float(H(c,d))+q)],.014,4),'bois','#a07a58')
def charrette(I,x,y,z,rz):
    M=Tr(x,y,z,rz=rz);A=lambda g,k,c,m=None,**q:I.add(g,k,c,M if m is None else M@m,**q);A(box(.75,.42,.06,.26),'planche','#a8713f');[A(box(.75,.03,.18,.3),'planche','#a8713f',Tr(0,u*.21,0)) for u in(-1,1)];[(A(torus(.22,.025,18,5),'bois','#6b4530',Tr(0,u*.27,.22)),[A(tube([(0,u*.27,.22),(.21*math.cos(a),u*.27,.22+.21*math.sin(a))],.014,4),'bois','#6b4530') for a in np.arange(8)/8*TAU]) for u in(-1,1)];[A(tube([(.36,u*.17,.3),(.95,u*.14,.1)],.022,5),'bois','#6b4530') for u in(-1,1)];A(caillou(.3,4,12,8,.75),'chaume','#d9b04f',Tr(-.05,0,.4))
