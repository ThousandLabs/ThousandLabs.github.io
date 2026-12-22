import sys,time,json;sys.path.insert(0,'.')
from proto import *
import lib,cv2
i=int(sys.argv[1]);SP=int(sys.argv[2]);TX=int(sys.argv[3]);D=sys.argv[4];t0=time.time();log=lambda *a:print(round(time.time()-t0),*a,flush=True)
sc=debut();I=Ile();S,H=campus(I);O={'sol':S,'props':I.objet('props'),'vert':I.objet('vert')};ciel(sc,[((-.72,-.5,.42),'#ffb884',3.0,.06),((.5,.8,.35),'#8f9dff',1.0,.3)],None,None,'#5a6cc0','#f0b0a0',.85);lib.FOND=.85;log('scène');import base64;_g=np.linspace(-1,1,128)*12.16;_x,_z=np.meshgrid(_g,_g);_h=np.clip((H(_x,_z)+1.5)/8,0,1);open(D+'/relief.txt','w').write(base64.b64encode((_h*255+.5).astype(np.uint8).tobytes()).decode());print('max',H(_x,_z).max())
for n in('sol','props'):
    o=O[n];actif(o);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.quads_convert_to_tris();bpy.ops.uv.smart_project(angle_limit=math.radians(62),island_margin=0,area_weight=.2,correct_aspect=False,scale_to_bounds=False);bpy.ops.uv.select_all(action='SELECT') if False else None;bpy.ops.object.mode_set(mode='OBJECT');log('uv',n)
    actif(o);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.pack_islands(rotate=True,margin_method='FRACTION',margin=3.4/TX,shape_method='AABB');bpy.ops.object.mode_set(mode='OBJECT');u=np.empty(len(o.data.loops)*2,np.float32);o.data.uv_layers.active.data.foreach_get('uv',u);u=u.reshape(-1,2,1)[:,:,0].reshape(-1,3,2);ar=abs((u[:,1,0]-u[:,0,0])*(u[:,2,1]-u[:,0,1])-(u[:,2,0]-u[:,0,0])*(u[:,1,1]-u[:,0,1])).sum()/2;log('rangé',n,'remplissage',round(float(ar),2),u.min(),u.max())
actif(O['vert']);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.quads_convert_to_tris();bpy.ops.object.mode_set(mode='OBJECT')
b=sc.render.bake;b.margin=8;b.use_clear=True
def cuit(o,typ,filt,sp,md,TX=TX):
    mode(sc,I,md);sc.cycles.samples=max(1,int(sp*(.5 if md=='lum' else .6 if md=='jour' else 1)));actif(o);kw=dict(type=typ,**({'pass_filter':filt} if filt else {}))
    if o is O['vert']:
        me=o.data;a=me.color_attributes.get('c') or me.color_attributes.new('c','FLOAT_COLOR','POINT');me.color_attributes.active_color=a;bpy.ops.object.bake(target='VERTEX_COLORS',**kw);v=np.empty(len(a.data)*4,np.float32);a.data.foreach_get('color',v);return v.reshape(-1,4)[:,:3].copy()
    im=bpy.data.images.new('b',TX,TX,float_buffer=True,alpha=False);im.colorspace_settings.name='Non-Color' if False else im.colorspace_settings.name
    for m in o.data.materials: n=m.node_tree.nodes.get('CUIT') or m.node_tree.nodes.new('ShaderNodeTexImage');n.name='CUIT';n.image=im;m.node_tree.nodes.active=n
    bpy.ops.object.bake(target='IMAGE_TEXTURES',**kw);v=np.empty(TX*TX*4,np.float32);im.pixels.foreach_get(v);bpy.data.images.remove(im);return v.reshape(TX,TX,4)[:,:,:3].copy()
R={}
for n,o in O.items():
    f=2 if n=='vert' else 1;R[n+'_a']=cuit(o,'DIFFUSE',{'COLOR'},2 if n!='vert' else 8,'tout');log(n,'albédo');R[n+'_j']=cuit(o,'DIFFUSE',{'DIRECT','INDIRECT'},SP*f,'jour',TX//2);log(n,'jour');R[n+'_l']=cuit(o,'DIFFUSE',{'DIRECT','INDIRECT'},SP*f,'lum',TX//2);log(n,'lampes');R[n+'_e']=cuit(o,'EMIT',None,1,'tout');log(n,'émission')
# géométrie
def geo(o,uv):
    me=o.data;n=len(me.loops);vi=np.empty(n,np.int32);me.loops.foreach_get('vertex_index',vi);co=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',co);co=co.reshape(-1,3);assert n==3*len(me.polygons);r=dict(co=np.stack([co[:,0],co[:,2],-co[:,1]],1),vi=vi)
    if uv: u=np.empty(n*2,np.float32);me.uv_layers.active.data.foreach_get('uv',u);r['uv']=u.reshape(-1,2)
    if 'grp' in me.attributes: g=np.empty(len(me.polygons),np.int32);me.attributes['grp'].data.foreach_get('value',g);r['grp']=g
    if 'vent' in me.attributes: w=np.empty(len(me.vertices),np.float32);me.attributes['vent'].data.foreach_get('value',w);r['vent']=w
    return r
for n,o in O.items():
    for k,v in geo(o,n!='vert').items(): R[f'{n}_{k}']=v
np.savez(f'{D}/ile{i}.npz',**R);c=lambda p:[float(p[0]),float(p[2]),float(-p[1])]
json.dump(dict(pts=I.pts,grps=I.grps,piv={k:{**v,'p':c(v['p'])} for k,v in I.piv.items()}),open(f'{D}/ile{i}.json','w'));log('fini')
