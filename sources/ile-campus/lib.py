"""Petite boîte à outils : formes, relief, matériaux, cuisson de la lumière et export pour le site."""
import bpy, numpy as np, math, random
from mathutils import Matrix, Vector
TAU=2*math.pi; rnd=random.Random(7)
# ---------- bruit ----------
_g=np.random.RandomState(5); PERM=np.concatenate([_g.permutation(256)]*2)
def bruit(x,y):
    x=np.asarray(x,float);y=np.asarray(y,float);X=np.floor(x).astype(int);Y=np.floor(y).astype(int);u=x-X;v=y-Y;a=u*u*(3-2*u);b=v*v*(3-2*v)
    h=lambda i,j:PERM[(PERM[(X+i)&255]+(Y+j))&255]/255
    return (h(0,0)*(1-a)+h(1,0)*a)*(1-b)+(h(0,1)*(1-a)+h(1,1)*a)*b
def fbm(x,y,n=5):
    s=0;a=.5
    for _ in range(n): s=s+a*bruit(x,y);x=x*2.03+7.1;y=y*2.03+3.7;a*=.5
    return s
def crete(x,y,n=5):
    s=0;a=.5
    for _ in range(n): r=1-np.abs(bruit(x,y)*2-1);s=s+a*r*r;x=x*2.1+5.3;y=y*2.1+1.9;a*=.5
    return s
def liss(a,b,v): t=np.clip((np.asarray(v,float)-a)/(b-a),0,1);return t*t*(3-2*t)
def mix(a,b,t): return a+(b-a)*t
def hx(c): c=c.lstrip('#');v=np.array([int(c[i:i+2],16)/255 for i in(0,2,4)]);return np.where(v<=.04045,v/12.92,((v+.055)/1.055)**2.4)
# ---------- transformations ---------- (repère Blender : z en haut, avant = -y)
def Tr(x=0,y=0,z=0,rz=0,rx=0,ry=0,s=1):
    S=Matrix.Diagonal((*((s,)*3 if np.isscalar(s) else s),1));return np.array(Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(ry,4,'Y')@Matrix.Rotation(rx,4,'X')@S)
def app(M,V): V=np.asarray(V,float);return V@M[:3,:3].T+M[:3,3]
# ---------- formes ----------
def box(w,d,h,z=0):
    a,b=w/2,d/2;V=[(-a,-b,z),(a,-b,z),(a,b,z),(-a,b,z),(-a,-b,z+h),(a,-b,z+h),(a,b,z+h),(-a,b,z+h)];return V,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
def lathe(p,n=16,cap=True,a0=0,a1=TAU):
    f=abs(a1-a0-TAU)<1e-6;m=n if f else n+1;V=[(r*math.cos(a0+(a1-a0)*i/n),r*math.sin(a0+(a1-a0)*i/n),z) for r,z in p for i in range(m)];F=[]
    for k in range(len(p)-1):
        for i in range(n): j=(i+1)%m if f else i+1;F.append((k*m+i,k*m+j,(k+1)*m+j,(k+1)*m+i))
    if cap and f:
        if p[0][0]>1e-4:F.append(tuple(range(m-1,-1,-1)))
        if p[-1][0]>1e-4:F.append(tuple((len(p)-1)*m+i for i in range(m)))
    return V,F
def cyl(r1,r2,h,n=12,z=0): return lathe([(r1,z),(r2,z+h)],n)
def sph(r=1,n=12,m=8,s=(1,1,1)): V,F=lathe([(max(1e-5,r*math.sin(math.pi*k/m)),-r*math.cos(math.pi*k/m)) for k in range(m+1)],n,False);return np.array(V)*np.array(s),F
def tube(P,R,n=8):
    P=[Vector(p) for p in P];R=[R]*len(P) if np.isscalar(R) else R;V=[];F=[];ref=None
    for i,p in enumerate(P):
        t=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized()
        if ref is None: ref=t.orthogonal().normalized()
        a=(ref-t*ref.dot(t)).normalized();ref=a;b=t.cross(a)
        for k in range(n): q=p+(a*math.cos(TAU*k/n)+b*math.sin(TAU*k/n))*R[i];V.append(tuple(q))
    for i in range(len(P)-1):
        for k in range(n): F.append((i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k))
    F.append(tuple(range(n-1,-1,-1)));F.append(tuple((len(P)-1)*n+k for k in range(n)));return V,F
def torus(R,r,N=48,n=6):  # dans le plan xz
    V=[((R+r*math.cos(b))*math.cos(a),r*math.sin(b),(R+r*math.cos(b))*math.sin(a)) for a in np.arange(N)/N*TAU for b in np.arange(n)/n*TAU];F=[(i*n+k,i*n+(k+1)%n,((i+1)%N)*n+(k+1)%n,((i+1)%N)*n+k) for i in range(N) for k in range(n)];return V,F
def ext(poly,d):  # polygone (x,z) tiré selon y
    n=len(poly);V=[(x,-d/2,z) for x,z in poly]+[(x,d/2,z) for x,z in poly];return V,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
def grille(f,nu,nv): V=[f(i/nu,j/nv) for j in range(nv+1) for i in range(nu+1)];return V,[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)]
def caillou(r,g=0,n=10,m=7,ap=.7):
    V,F=sph(1,n,m);V=np.array(V);k=.72+.55*fbm(V[:,0]*1.3+g*3.1+20,V[:,1]*1.3+V[:,2]*1.7+g+20,3);V=V*k[:,None]*r;V[:,2]*=ap;return V,F
# ---------- assemblage ----------
def oriente(W,F,vers=None,seule=False):
    """faces vers l'extérieur : volume signé pour une forme fermée, sinon tournées vers la caméra et le ciel"""
    A={};K={};w=[K.setdefault(tuple(np.round(v,3)),len(K)) for v in W];D=np.array([-.12,-.7,.7] if vers is None else vers,float)
    if seule:
        d=np.array([-.1,-.45,.85]);return [q if float(np.cross(W[q[1]]-W[q[0]],W[q[2]]-W[q[0]])@d)>=0 else tuple(reversed(q)) for q in F]
    for q in F:
        q=[w[t] for t in q];q=[t for k,t in enumerate(q) if t!=q[k-1]]
        for a,b in zip(q,(*q[1:],q[0])): k=(min(a,b),max(a,b));A[k]=A.get(k,0)+1
    P=[(q[0],q[k],q[k+1]) for q in F for k in range(1,len(q)-1)];P=np.array(P);a,b,c=W[P[:,0]],W[P[:,1]],W[P[:,2]];n=np.cross(b-a,c-a)
    if vers is None and sum(v==1 for v in A.values())<=.02*len(A): v=((a-W.mean(0))*n).sum()
    else: v=(n@D).sum()
    return [tuple(reversed(q)) for q in F] if v<0 else F
class Ile:
    def __init__(s): s.P={'props':[],'vert':[]};s.pts=[];s.lum=[];s.piv={}
    def add(s,g,kind,col,M=None,sm=False,grp='fixe',ou='props',lc=None,vent=None,em=0,vers=None):
        V,F=g;V=np.asarray(V,float);W=V if M is None else app(M,V)
        F=oriente(W,F,vers,kind=='feuille' and not sm)
        if ou=='props' and kind in('uni','tissu','metal','bois','pierre'):
            f=F[len(F)//2];ar=np.mean([np.linalg.norm(np.cross(W[q[1]]-W[q[0]],W[q[2]]-W[q[0]])) for q in F[::max(1,len(F)//8)]])
            if ar<(.0062 if sm else .0016): ou='vert'
        s.P[ou].append((W,F,kind,hx(col) if isinstance(col,str) else np.array(col),sm,grp,V if lc is None else np.asarray(lc,float),rnd.random(),vent if vent is not None else 0,em))
    def objet(s,ou):
        L=s.P[ou];V=np.concatenate([p[0] for p in L]);F=[];off=0;mi=[];sm=[];gr=[];kinds=sorted({p[2] for p in L});grps=['fixe']+sorted({p[5] for q in s.P.values() for p in q}-{'fixe'})
        for W,f,k,c,sh,g,lc,t,ve,em in L:
            F+=[tuple(i+off for i in q) for q in f];off+=len(W);n=len(f);mi+=[kinds.index(k)]*n;sm+=[sh]*n;gr+=[grps.index(g)]*n
        me=bpy.data.meshes.new(ou);me.from_pydata(V.tolist(),[],F);
        for k in kinds: me.materials.append(MAT(k))
        me.polygons.foreach_set('material_index',mi);me.polygons.foreach_set('use_smooth',sm)
        def at(n,ty,do,d): a=me.attributes.new(n,ty,do);a.data.foreach_set({'FLOAT_VECTOR':'vector','FLOAT':'value','INT':'value'}[ty],np.asarray(d,np.int32 if ty=='INT' else np.float32).ravel())
        at('lc','FLOAT_VECTOR','POINT',np.concatenate([p[6] for p in L]));at('col','FLOAT_VECTOR','POINT',np.concatenate([np.tile(p[3],(len(p[0]),1)) for p in L]));at('tint','FLOAT','POINT',np.concatenate([np.full(len(p[0]),p[7]) for p in L]));at('em','FLOAT','POINT',np.concatenate([np.full(len(p[0]),p[9]) for p in L]))
        at('vent','FLOAT','POINT',np.concatenate([np.broadcast_to(p[8],len(p[0])) for p in L]));at('grp','INT','FACE',gr);me.validate();o=bpy.data.objects.new(ou,me);bpy.context.scene.collection.objects.link(o);s.grps=grps;return o
    def lampe(s,x,y,z,col,p,r=.12): l=bpy.data.lights.new('l','POINT');l.color=hx(col);l.energy=p;l.shadow_soft_size=r;o=bpy.data.objects.new('l',l);o.location=(x,y,z);bpy.context.scene.collection.objects.link(o);s.lum.append(o)
    def pt(moi,t,x,y,z,**k): moi.pts.append(dict(t=t,p=[round(float(x),3),round(float(z),3),round(float(-y),3)],**k))
# ---------- matériaux ----------
_M={}
def MAT(k):
    if k in _M: return _M[k]
    m=bpy.data.materials.new(k);_M[k]=m;m.use_nodes=True;nt=m.node_tree;N=nt.nodes;N.clear();ln=nt.links.new
    def nd(t,**kw):
        n=N.new('ShaderNode'+t)
        for a,b in kw.items():
            if a.startswith('_'): n.inputs[a[1:].replace('_',' ')].default_value=b
            else: setattr(n,a,b)
        return n
    def att(n): a=nd('Attribute');a.attribute_name=n;return a
    def mth(op,a,b=None,c=None,cl=False):
        n=nd('Math',operation=op);n.use_clamp=cl
        for i,v in enumerate((a,b,c)):
            if v is None: continue
            if hasattr(v,'links'): ln(v,n.inputs[i])
            else: n.inputs[i].default_value=v
        return n.outputs[0]
    def noise(v,sc,det=4,rug=.55,ech=None):
        if ech: mp=nd('Mapping');mp.inputs['Scale'].default_value=ech;ln(v,mp.inputs['Vector']);v=mp.outputs[0]
        n=nd('TexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=det;n.inputs['Roughness'].default_value=rug;ln(v,n.inputs['Vector']);return n.outputs[0]
    def rampe(v,a,b,x,y): n=nd('MapRange',_From_Min=a,_From_Max=b,_To_Min=x,_To_Max=y);n.interpolation_type='SMOOTHSTEP';ln(v,n.inputs[0]);return n.outputs[0]
    def mul(c,f): n=nd('VectorMath',operation='SCALE');ln(c,n.inputs[0]);ln(f,n.inputs['Scale']);return n.outputs[0]
    def mel(a,b,f):
        n=nd('Mix');n.data_type='RGBA';S=[q for q in n.inputs if q.enabled]
        if hasattr(f,'links'): ln(f,S[0])
        else: S[0].default_value=f
        for v,q in((a,S[1]),(b,S[2])):
            if hasattr(v,'links'): ln(v,q)
            else: q.default_value=(*hx(v),1)
        return [o for o in n.outputs if o.enabled][0]
    out=nd('OutputMaterial');bs=nd('BsdfDiffuse');lc=att('lc').outputs['Vector'];col=att('col').outputs['Vector'];ti=att('tint').outputs['Fac'];geo=nd('NewGeometry');pos=geo.outputs['Position']
    dec=nd('VectorMath',operation='ADD');ln(lc,dec.inputs[0]);cb=nd('CombineXYZ');ln(mth('MULTIPLY',ti,37.),cb.inputs[0]);ln(mth('MULTIPLY',ti,19.),cb.inputs[1]);ln(cb.outputs[0],dec.inputs[1]);lt=dec.outputs[0];H=None;force=.3;C=col;bev=.012
    if k=='bois': g=noise(lt,9,5,.6,(3,3,.35));C=mul(col,rampe(g,.25,.75,.5,1.35));H=g;force=.35
    elif k=='planche': # planches le long de x
        s=nd('SeparateXYZ');ln(lc,s.inputs[0]);f=mth('FRACT',mth('MULTIPLY',mth('ADD',s.outputs[1],s.outputs[2]),8.));j=rampe(mth('ABSOLUTE',mth('SUBTRACT',f,.5)),.4,.5,1,.25);g=noise(lt,8,5,.6,(.4,4,4));C=mul(mul(col,rampe(g,.25,.75,.55,1.3)),j);H=j;force=.5
    elif k=='pierre': a=noise(lt,3,6,.6);b=noise(lt,24,3,.6);C=mul(mul(col,rampe(a,.3,.7,.62,1.25)),rampe(b,.3,.7,.8,1.15));H=mth('ADD',a,mth('MULTIPLY',b,.35));force=.55
    elif k in('brique','bloc'):
        s=nd('SeparateXYZ');ln(lc,s.inputs[0]);q=nd('CombineXYZ');ln(mth('ADD',s.outputs[0],s.outputs[1]),q.inputs[0]);ln(s.outputs[2],q.inputs[1]);br=nd('TexBrick');br.inputs['Scale'].default_value=1;br.inputs['Brick Width'].default_value=.3 if k=='bloc' else .16;br.inputs['Row Height'].default_value=.15 if k=='bloc' else .07;br.inputs['Mortar Size'].default_value=.011 if k=='bloc' else .006;br.inputs['Mortar Smooth'].default_value=.5;br.inputs['Color1'].default_value=(.72,.72,.72,1);br.inputs['Color2'].default_value=(1.2,1.2,1.2,1);br.inputs['Mortar'].default_value=(.4,.4,.4,1);ln(q.outputs[0],br.inputs['Vector']);n=nd('VectorMath',operation='MULTIPLY');ln(col,n.inputs[0]);ln(br.outputs[0],n.inputs[1]);a=noise(lt,5,6,.6);C=mul(n.outputs[0],rampe(a,.3,.7,.65,1.25));H=mth('ADD',mth('MULTIPLY',br.outputs[1],-1.),mth('MULTIPLY',a,.5));force=.6
    elif k=='tuile': # lc = (u le long du toit, v dans la pente)
        s=nd('SeparateXYZ');ln(lc,s.inputs[0]);r=mth('MULTIPLY',s.outputs[1],11.);rg=mth('FLOOR',r);u=mth('ADD',mth('MULTIPLY',s.outputs[0],10.),mth('MULTIPLY',mth('MODULO',rg,2.),.5));fu=mth('FRACT',u);fv=mth('FRACT',r);bo=mth('SQRT',mth('MAXIMUM',mth('SUBTRACT',.27,mth('POWER',mth('ABSOLUTE',mth('SUBTRACT',fu,.5)),2.)),0.));H=mth('ADD',mth('MULTIPLY',bo,1.2),mth('MULTIPLY',fv,-.8));w=nd('TexWhiteNoise');cc=nd('CombineXYZ');ln(mth('FLOOR',u),cc.inputs[0]);ln(rg,cc.inputs[1]);ln(ti,cc.inputs[2]);ln(cc.outputs[0],w.inputs[0]);C=mul(mul(col,rampe(w.outputs[0],0,1,.68,1.28)),rampe(fv,.72,1,1,.42));C=mul(C,rampe(noise(lt,2.5),.3,.7,.75,1.15));force=.7
    elif k=='chaume': g=noise(lt,14,4,.7,(3,.3,3));C=mul(col,rampe(g,.25,.75,.45,1.35));H=g;force=.7
    elif k=='crepi': a=noise(lt,2.2,5,.6);s=nd('SeparateXYZ');ln(lc,s.inputs[0]);C=mul(mul(col,rampe(a,.3,.75,.78,1.12)),rampe(s.outputs[2],0,.35,.62,1));H=noise(lt,18,4,.7);force=.22
    elif k=='tissu': C=mul(col,rampe(noise(lt,6,3),.3,.7,.82,1.12));bev=0
    elif k=='metal': C=mul(col,rampe(noise(lt,7,5,.65),.3,.7,.7,1.2));bev=.008
    elif k=='feuille': C=mul(mul(col,rampe(ti,0,1,.72,1.3)),rampe(noise(pos,3,3),.3,.7,.7,1.25));bev=0
    elif k=='dalle': # sol de l'arène : anneaux de pierre, étoile incrustée
        s=nd('SeparateXYZ');ln(lc,s.inputs[0]);r=mth('SQRT',mth('ADD',mth('POWER',s.outputs[0],2.),mth('POWER',s.outputs[1],2.)));a=mth('ARCTAN2',s.outputs[1],s.outputs[0]);rg=mth('MULTIPLY',r,2.55);ir=mth('FLOOR',rg);nb=mth('MULTIPLY',mth('ADD',mth('MULTIPLY',ir,3.),4.),1/TAU);aa=mth('ADD',mth('MULTIPLY',mth('ADD',a,math.pi),nb),mth('MULTIPLY',ir,.37));w=nd('TexWhiteNoise');cc=nd('CombineXYZ');ln(mth('FLOOR',aa),cc.inputs[0]);ln(ir,cc.inputs[1]);ln(cc.outputs[0],w.inputs[0])
        j1=rampe(mth('ABSOLUTE',mth('SUBTRACT',mth('FRACT',rg),.5)),.455,.495,1,0);d=mth('MULTIPLY',mth('SUBTRACT',.5,mth('ABSOLUTE',mth('SUBTRACT',mth('FRACT',aa),.5))),mth('DIVIDE',r,nb));j2=rampe(d,.006,.022,0,1);j=mth('MULTIPLY',j1,j2);b=noise(lt,3,6,.62);C=mul(mul(col,rampe(w.outputs[0],0,1,.72,1.22)),rampe(b,.3,.7,.68,1.2))
        et=mth('MULTIPLY',mth('ABSOLUTE',mth('SUBTRACT',mth('FRACT',mth('MULTIPLY',a,8/TAU)),.5)),2.);bord=mth('ADD',1.15,mth('MULTIPLY',et,.95));dans=rampe(mth('SUBTRACT',r,bord),-.02,.02,1,0);C=mel(C,mul(mel('#b5523a','#2f6f9e',rampe(s.outputs[0],-.05,.05,0,1)),rampe(b,.3,.7,.6,1.2)),mth('MULTIPLY',dans,rampe(noise(lt,5,5,.7),.36,.52,0,.8)));C=mul(C,rampe(j,0,1,.36,1));H=mth('ADD',j,mth('MULTIPLY',b,.5));force=.5
    elif k.startswith('sol'):
        s=nd('SeparateXYZ');ln(pos,s.inputs[0]);z=s.outputs[2];ns=nd('SeparateXYZ');ln(geo.outputs['Normal'],ns.inputs[0]);pl=ns.outputs[2];c=PAL[k];n1=noise(pos,.9,6,.6);n2=noise(pos,5,6,.62);n3=noise(pos,22,4,.65)
        st=mth('ADD',mth('MULTIPLY',z,5.2),mth('MULTIPLY',n1,5.));fs=noise(pos,1.6,5,.6,(.35,.35,5.5));roc=mel(c['r1'],c['r2'],rampe(fs,.36,.64,0,1));roc=mul(roc,rampe(n2,.28,.72,.55,1.3));vo=nd('TexVoronoi',feature='DISTANCE_TO_EDGE');vo.inputs['Scale'].default_value=2.1;mp=nd('Mapping');mp.inputs['Scale'].default_value=(1,1,.6);ad=nd('VectorMath',operation='ADD');ln(pos,ad.inputs[0]);nz=nd('TexNoise');nz.inputs['Scale'].default_value=2.;ln(pos,nz.inputs['Vector']);ln(mul(nz.outputs['Color'],mth('ADD',.5,0.)),ad.inputs[1]);ln(ad.outputs[0],mp.inputs[0]);ln(mp.outputs[0],vo.inputs['Vector']);fis=rampe(vo.outputs[0],0,.05,.45,1);roc=mul(roc,fis)
        he=mel(c['h1'],c['h2'],rampe(n1,.38,.62,0,1));he=mul(he,rampe(n3,.3,.7,.62,1.3));he=mel(he,c['h3'],rampe(n2,.56,.72,0,.55));sa=mul(mel(c['s1'],c['s2'],rampe(n1,.35,.65,0,1)),rampe(noise(pos,9,3,.5,(1,.25,1)),.3,.7,.86,1.08));zb=mth('ADD',z,mth('MULTIPLY',mth('SUBTRACT',n2,.5),.28))
        C=mel(sa,he,rampe(zb,c['z0'],c['z0']+.22,0,1));C=mel(C,mul(mel(c['t1'],c['t2'],rampe(n2,.4,.6,0,1)),rampe(n3,.3,.7,.75,1.2)),mth('MULTIPLY',att('chemin').outputs['Fac'],1.));C=mel(roc,C,rampe(mth('ADD',pl,mth('MULTIPLY',mth('SUBTRACT',n2,.5),.35)),.66,.84,0,1));C=mul(C,rampe(z,-.12,.16,.42,1));H=mth('ADD',mth('ADD',mth('MULTIPLY',n2,rampe(pl,.7,.88,.8,.35)),mth('MULTIPLY',n3,.22)),mth('MULTIPLY',fis,rampe(pl,.66,.84,.34,0)));force=.85;bev=0
    ln(C,bs.inputs['Color']);nor=None
    if bev: b=nd('Bevel');b.samples=4;b.inputs['Radius'].default_value=bev;nor=b.outputs[0]
    if H is not None:
        b=nd('Bump');b.inputs['Strength'].default_value=force;b.inputs['Distance'].default_value=.05 if not k.startswith('sol') else .12;ln(H,b.inputs['Height'])
        if nor: ln(nor,b.inputs['Normal'])
        nor=b.outputs[0]
    if nor: ln(nor,bs.inputs['Normal'])
    em=nd('Emission');ln(col,em.inputs[0]);v=nd('Value');v.name='EMI';v.outputs[0].default_value=1;ln(mth('MULTIPLY',att('em').outputs['Fac'],v.outputs[0]),em.inputs[1]);ad=nd('AddShader');ln(bs.outputs[0],ad.inputs[0]);ln(em.outputs[0],ad.inputs[1]);ln(ad.outputs[0],out.inputs[0]);return m
PAL={'sol0':dict(r1='#a8694c',r2='#d99a6c',h1='#6f9440',h2='#93ad48',h3='#c9b45a',s1='#f0cf98',s2='#e3b878',t1='#d9b27a',t2='#c79a62',z0=.62),
     'sol1':dict(r1='#9a6248',r2='#d8a06e',h1='#8a9444',h2='#a9a650',h3='#c8ad5e',s1='#edc88e',s2='#dcae72',t1='#d8b586',t2='#bf9668',z0=.42),
     'sol2':dict(r1='#6f5a66',r2='#a88a84',h1='#4f7d43',h2='#6b9448',h3='#a39a50',s1='#dcbc92',s2='#c49c78',t1='#c7a27a',t2='#a07c62',z0=.45)}
# ---------- terrain ----------
def terrain(i,H,ray,chem,N=250,tris=26000):
    L=ray*1.28;g=np.linspace(-L,L,N);X,Y=np.meshgrid(g,g);Z=H(X,-Y);V=np.stack([X,Y,Z],-1);gx,gy=np.gradient(Z,g[1]-g[0])[::-1];p=np.hypot(gx,gy);f=liss(.7,1.8,p);
    # corniches : la roche avance et recule selon la hauteur
    c=(bruit(Z*2.6+X*.25+9,Y*.35+4)-.5)*.5*f;nx=-gx/(p+1e-6);ny=-gy/(p+1e-6);V[...,0]+=nx*c;V[...,1]+=ny*c;V[...,2]+=(crete(X*.9+3,Y*.9+Z)-.45)*.22*f
    idx=np.arange(N*N).reshape(N,N);q=np.stack([idx[:-1,:-1],idx[:-1,1:],idx[1:,1:],idx[1:,:-1]],-1).reshape(-1,4);bas=Z.ravel()[q].max(1)>-.42;q=q[bas];u=np.unique(q);mp=-np.ones(N*N,int);mp[u]=np.arange(len(u));me=bpy.data.meshes.new('sol');me.from_pydata(V.reshape(-1,3)[u].tolist(),[],mp[q].tolist());me.materials.append(MAT(f'sol{i}'));me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o=bpy.data.objects.new('sol',me);bpy.context.scene.collection.objects.link(o)
    actif(o);d=o.modifiers.new('d','DECIMATE');d.ratio=min(1,tris/(2*len(q)));bpy.ops.object.modifier_apply(modifier='d');me=o.data;n=len(me.vertices);W=np.empty(n*3);me.vertices.foreach_get('co',W);W=W.reshape(-1,3);a=me.attributes.new('chemin','FLOAT','POINT');a.data.foreach_set('value',np.asarray(chem(W[:,0],-W[:,1]),np.float32)*np.ones(n,np.float32));return o
def actif(o):
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
# ---------- scène et cuisson ----------
def debut():
    bpy.ops.wm.read_factory_settings(use_empty=True);_M.clear();sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.render.threads_mode='AUTO';sc.cycles.max_bounces=3;sc.cycles.diffuse_bounces=3;sc.cycles.use_denoising=False;sc.view_settings.view_transform='Standard';w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;return sc
def ciel(sc,sun,s_col,s_f,haut,hor,f):
    nt=sc.world.node_tree;N=nt.nodes;N.clear();o=N.new('ShaderNodeOutputWorld');b=N.new('ShaderNodeBackground');t=N.new('ShaderNodeTexCoord');s=N.new('ShaderNodeSeparateXYZ');r=N.new('ShaderNodeMapRange');r.inputs[1].default_value=-.1;r.inputs[2].default_value=.7;m=N.new('ShaderNodeMix');m.data_type='RGBA';S=[q for q in m.inputs if q.enabled];S[1].default_value=(*hx(hor),1);S[2].default_value=(*hx(haut),1);l=nt.links.new;l(t.outputs['Generated'],s.inputs[0]);l(s.outputs[2],r.inputs[0]);l(r.outputs[0],S[0]);l([q for q in m.outputs if q.enabled][0],b.inputs[0]);b.inputs[1].default_value=f;b.name='FOND';l(b.outputs[0],o.inputs[0])
    for d,c,e,a in sun: L=bpy.data.lights.new('soleil','SUN');L.color=hx(c);L.energy=e;L.angle=a;q=bpy.data.objects.new('soleil',L);q.rotation_euler=(-Vector(d)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(q)
def mode(sc,I,m):
    for o in sc.objects:
        if o.name.startswith('soleil'): o.hide_render=m=='lum'
    sc.world.node_tree.nodes['FOND'].inputs[1].default_value=FOND if m!='lum' else 0
    for l in I.lum: l.hide_render=m=='jour'
    for q in _M.values(): q.node_tree.nodes['EMI'].outputs[0].default_value=0 if m=='jour' else 1
FOND=1.
