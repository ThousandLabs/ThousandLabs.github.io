"""Débruite, assemble et compresse les îles pour le site : un module par île, deux tailles d'images."""
import numpy as np,cv2,json,gzip,base64,sys,os;sys.path.insert(0,'.')
from pyoidn import denoise
D=sys.argv[1];OUT='cuit/sortie';os.makedirs(OUT,exist_ok=True);tot=0
enc=lambda x,k:(np.clip(x/k,0,1)**(1/2.2)*255+.5).astype(np.uint8)
def debr(j):
    f=(j.max(2)<=0).astype(np.uint8)  # trous de l'atlas : comblés pour ne pas noircir les bords
    if f.any() and not f.all(): j=cv2.inpaint(enc(j[:,:,:3],6),f,3,cv2.INPAINT_TELEA) if False else j
    return np.asarray(denoise(j.astype(np.float32).copy(),hdr=True))
def b64(a): return base64.b64encode(gzip.compress(a.tobytes(),9)).decode()
H2=4.4
for i in (3,):
    if not os.path.exists(f'{D}/ile{i}.npz'): continue
    R=np.load(f'{D}/ile{i}.npz');M=json.load(open(f'{D}/ile{i}.json'));lo=np.min([R[f'{n}_co'].min(0) for n in('sol','props','vert')],0);hi=np.max([R[f'{n}_co'].max(0) for n in('sol','props','vert')],0);q=lambda c:((c-lo)/(hi-lo)*8191+.5).astype(np.uint16);M.update(lo=lo.round(4).tolist(),ta=((hi-lo)*65535/8191).round(4).tolist(),m=[]);B=[];off=0
    def pose(a,t):
        global off
        if off%4: B.append(b'\0'*(4-off%4));off+=4-off%4
        # différences entre voisins, puis octets faibles et forts séparés : bien plus facile à compresser
        a=np.ascontiguousarray(a.astype(t));k=a.shape[1] if a.ndim>1 else 1;r=[off,int(a.size),k];f=a.reshape(-1,k);d=np.concatenate([f[:1],f[1:]-f[:-1]]).T.ravel()
        if t!=np.uint8: w=d.astype(np.int16 if t==np.uint16 else np.int32).astype(np.int64);d=((w<<1)^(w>>63)).astype(t)
        b=d.view(np.uint8).reshape(-1,a.itemsize).T.tobytes();B.append(b);off+=len(b);return r
    for n in('sol','props','vert'):
        co,vi=R[n+'_co'],R[n+'_vi'];g=R[n+'_grp'] if n+'_grp' in R else np.zeros(len(vi)//3,int);T=vi.reshape(-1,3)
        if n=='sol': ok=co[T][:,:,1].max(1)>-.42;T=T[ok];sel=ok
        else: sel=np.ones(len(T),bool)
        co2=q(co)
        if n!='vert':
            u=R[n+'_uv'].reshape(-1,3,2)[sel].reshape(-1,2).copy();u[:,1]=1-u[:,1];u=(np.clip(u,0,1)*8191+.5).astype(np.uint16);A=np.concatenate([co2[T.ravel()],u],1)
        else:
            a=R['vert_a'];j=np.clip(a*R['vert_j']+R['vert_e']*.35,0,None);l=a*R['vert_l']+R['vert_e'];A=np.concatenate([co2,(np.clip(R['vert_vent'],0,.2)/.2*255).astype(np.uint16)[:,None],enc(j,1.6),enc(l,4)],1)[T.ravel()]
        U,inv=np.unique(A,axis=0,return_inverse=True);inv=inv.ravel();ordre=np.full(len(U),-1);ix=[];P=[];k=0;gr=g[sel]
        for gi in np.unique(gr):  # sommets rangés dans l'ordre d'usage
            q3=inv.reshape(-1,3)[gr==gi]
            if n!='sol' and len(q3)>3000: c3=co[T[gr==gi]];m3=c3.mean(1);lp=(i==2)&(n=='vert')&(np.hypot(m3[:,0]+4.35,m3[:,2]+3.4)<1.75)&(m3[:,1]>H2);q3=q3[np.argsort(-np.linalg.norm(np.cross(c3[:,1]-c3[:,0],c3[:,2]-c3[:,0]),axis=1)//.004-lp*1e6,kind='stable')]  # grandes faces d'abord : de loin, on s'arrête avant les brins d'herbe
            t=q3.ravel();P.append([M['grps'][gi],k,len(t)]);ix.append(t);k+=len(t)
        t=np.concatenate(ix);_,pr=np.unique(t,return_index=True);o=t[np.sort(pr)];ordre[o]=np.arange(len(o));t=ordre[t];U=U[o];e=dict(n=n,p=P,pos=pose(U[:,:3],np.uint16),ix=pose(t,np.uint32 if len(U)>65535 else np.uint16),gd=len(U)>65535)
        if n!='vert': e['uv']=pose(U[:,3:5],np.uint16)
        else: e.update(ve=pose(U[:,3],np.uint8),cj=pose(U[:,4:7],np.uint8),cl=pose(U[:,7:10],np.uint8))
        M['m'].append(e);print(i,n,'triangles',len(t)//3,'sommets',len(U))
        if n!='vert':
            a=R[n+'_a'];N=a.shape[0];j=cv2.resize(debr(R[n+'_j']),(N,N),interpolation=cv2.INTER_CUBIC);l=cv2.resize(debr(R[n+'_l']),(N,N),interpolation=cv2.INTER_CUBIC);J=enc(np.clip(a*j+R[n+'_e']*.35,0,None),1.6)[::-1,:,::-1];L=enc(np.clip(a*l+R[n+'_e'],0,None),4)[::-1,:,::-1]
            for s,(tj,tl,qj,ql) in dict(g=(2048,1024,76,72)).items():
                for nm,im,t_,ql_ in((f'{n}j',J,tj,qj),(f'{n}l',L,tl,ql)): f=f'{OUT}/{i}{nm}-{s}.webp';cv2.imwrite(f,cv2.resize(im,(t_,t_),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,ql_]);print('  ',os.path.basename(f),os.path.getsize(f)//1024,'Ko')
    del M['grps'];raw=np.frombuffer(b''.join(B),np.uint8);open(f'{OUT}/ile{i}.js','w').write('export default '+json.dumps(M,separators=(',',':'))[:-1]+',"b":"'+b64(raw)+'"};\n');print(i,'module',os.path.getsize(f'{OUT}/ile{i}.js')//1024,'Ko')
