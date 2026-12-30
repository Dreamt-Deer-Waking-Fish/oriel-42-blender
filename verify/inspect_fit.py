"""ORIEL | inspect a trusted Blender file. No scene writes, no external libraries."""
import bpy,sys,json,math
from mathutils import Vector

CTRL='00  |  Fit controls'
NAMES=[side+' '+k for side in 'LR' for k in ('rail','toe','cant')]
LIMITS=((0,8),(-10,10),(-4,12))*2
START=(4,5,6,4,5,6)
GOAL={"L":{"disc":[123.413,-1.1746,-17.9574],"screen":[90.5163,0.5494,-12.1489],"axis":[101,0,-14]},"R":{"disc":[-123.5545,3.1698,-6.7954],"screen":[-90.4502,-1.4827,-5.628],"axis":[-101,0,-6]}}
GATE=.07
s=bpy.context.scene
def need(ok,msg):
    if not ok:raise ValueError(msg)
def pull():
    h=s.objects.get(CTRL)
    need(h is not None,'Control object missing')
    q=tuple(h.get(v) for v in NAMES)
    need(all(type(v) is int and a<=v<=b for v,(a,b) in zip(q,LIMITS)),'Settings must be integers within the declared ranges')
    return q

def pose(q):
    h=s.objects[CTRL]
    for n,v in zip(NAMES,q):h[n]=v
    h.update_tag()
    bpy.context.view_layer.update()
    bpy.context.evaluated_depsgraph_get().update()
    need(tuple(q)==pull(),'Failed to set controls')
def obj(k,n):
    name=k+' | '+n
    o=s.objects.get(name)
    need(o is not None and not o.hide_render and not o.hide_viewport and not o.hide_get() and o.visible_get(),name+' missing or hidden')
    return o
def triple(v):return [round(float(t),5) for t in v]
def err(x,y):return max(abs(a-b) for a,b in zip(x,y))
def cap(k,n):
    # The two largest many-sided planar ends survive the native bevel.
    o=obj(k,n).evaluated_get(bpy.context.evaluated_depsgraph_get())
    mesh=o.to_mesh()
    try:
        poly=[p for p in mesh.polygons if len(p.vertices)>=48]
        need(len(poly)==2,n+' cap count')
        v=[(o.matrix_world@p.center)*1000 for p in poly]
        need(all(math.isfinite(t) for p in v for t in p),n+' nonfinite')
        if n=='Ear screen':return min(v,key=lambda p:abs(p.x))
        if n=='Medallion':return max(v,key=lambda p:abs(p.x))
        return .5*(v[0]+v[1])
    finally:o.to_mesh_clear()
def how(k):
    return {'disc':triple(cap(k,'Medallion')),'screen':triple(cap(k,'Ear screen')),
            'axis':triple((cap(k,'A Pivot')+cap(k,'B Pivot'))/2)}
def expected(k,q):
    sign=1 if k=='L' else -1
    a,b,c=q[:3] if k=='L' else q[3:]
    y=math.radians(sign*b);w=math.radians(c)
    direction=(sign*math.cos(y)*math.cos(w),sign*math.sin(y)*math.cos(w),-math.sin(w))
    p=(101*sign,0,-2*a)
    return {name:triple([p[i]+d*direction[i] for i in range(3)])for name,d in [('axis',0.),('disc',22.79),('screen',-10.66)]}
def delta(a,b):
    return max(err(a[name],b[name])for name in ('axis','disc','screen'))
def observe():
    q=pull()
    data={k:how(k) for k in 'LR'}
    for k in data:need(delta(data[k],expected(k,q))<.009,k+' geometry does not follow the control readings')
    return data

def native():
    need(s.name=='ORIEL 42 | Fitting room','Unexpected scene')
    need(s.unit_settings.system=='METRIC' and abs(s.unit_settings.scale_length-1)<1e-7,'Metre scale changed')
    need(not bpy.data.libraries and not bpy.data.actions and not bpy.data.armatures,'Unexpected external dependencies or actions')
    need(not [i for i in bpy.data.images if i.source in ('FILE','SEQUENCE','MOVIE')],'Unexpected image file')
    need(not [v for v in bpy.data.fonts if v.filepath not in ('<builtin>','<builtin>Regular','')],'Unknown font')
    need(len([o for o in s.objects if o.type=='CAMERA'])==5,'Missing product cameras')
    need(s.objects.get('Bow | Woven crown') is not None,'Crown missing')
    drivers=[f for o in s.objects if o.animation_data for f in o.animation_data.drivers]
    need(len(drivers)==6 and all(f.is_valid and not f.mute and f.driver.is_valid and f.driver.is_simple_expression for f in drivers),'Six live simple drivers required')
    need({v.targets[0].data_path for f in drivers for v in f.driver.variables if v.targets[0].id==s.objects[CTRL]}=={'["'+k+'"]'for k in NAMES},'Lost control variable')
    for k in 'LR':
        h=obj(k,'Anchor');c=obj(k,'Slide');t=obj(k,'Swivel');b=obj(k,'Trunnion')
        need(c.parent==h and t.parent==c and b.parent==t,'Joint chain changed')
        for name in ('Cushion','Enamel cap','Chassis','Grille backing','Vanes','Medallion','Ear screen','Socket centre','Bayonet','Main joint','Channel'):
            need(obj(k,name).parent==b,name+' detached')
        for name in ('A Pivot','B Pivot','Forged arc','Yoke saddle'):
            need(obj(k,name).parent==t,name+' detached')
        for name in ('Runner 1','Runner -1','Stem centre'):
            need(obj(k,name).parent==c,name+' detached')
        need(obj(k,'Channel').data.body==k,'Channel mark changed')
        for name,count in [('Vanes',84),('Knurl',38)]:
            item=obj(k,name)
            ar=[m for m in item.modifiers if m.type=='ARRAY' and m.show_render and m.show_viewport and m.use_object_offset]
            need(len(ar)==1 and ar[0].count==count and ar[0].offset_object is not None,name+' array missing or changed')
            need(abs(ar[0].offset_object.rotation_euler[0 if name=='Vanes' else 2]-math.tau/count)<1e-5,name+' array pitch')
        for name in ('Cushion','Enamel cap','Chassis'):
            need(any(m.type=='SUBSURF' and m.show_viewport and m.show_render for m in obj(k,name).modifiers),name+' live subdivision')
        need(obj(k,'Inner braid').type=='MESH' and obj(k,'Scallop').type=='CURVE','Pad edge or stitch work missing')
        need(any(m.type=='BEVEL' and m.show_render and m.show_viewport for m in obj(k,'Heel').modifiers),'Guide bevel missing')
    need(s.camera is not None,'No active camera')
    return {'objects':len(s.objects),'drivers':len(drivers),'materials':len([m for m in bpy.data.materials if m.users>0])}

def shape():
    # Test movable geometry as local bounds from evaluated vertices rather than object origins.
    graph=bpy.context.evaluated_depsgraph_get()
    checks=0
    for k in 'LR':
        for n,lo,hi in [('Cushion',(-34.35,-44.85,-55.15),(-33.17,-43.85,-54.02)),
                        ('Enamel cap',(4.1,-43.48,-53.48),(4.99,-42.72,-52.82)),
                        ('Forged arc',(-5.9,-52.3,-.05),(-5.4,-51.8,.05))]:
            base=obj(k,'Swivel' if n=='Forged arc' else 'Trunnion').evaluated_get(graph)
            o=obj(k,n).evaluated_get(graph)
            rel=base.matrix_world.inverted()@o.matrix_world
            mesh=o.to_mesh()
            try:
                v=[(rel@p.co)*1000 for p in mesh.vertices]
                lows=[min(p[i]for p in v)for i in range(3)]
                need(all(a<=x<=b for x,a,b in zip(lows,lo,hi)),k+' '+n+' surface changed '+str(lows))
                if n=='Cushion':
                    inner=min(abs(p.y) for p in v if abs(p.z)<.18)
                    inside=min(abs(p.z) for p in v if abs(p.y)<.18)
                    need(23.8<=inner<=25 and 34.5<=inside<=36.2,'Cushion aperture')
                checks+=1
            finally:o.to_mesh_clear()
    return checks

def run(mode,trial=True):
    need(mode in ('source','answer','measure'),'Use source, answer or measure')
    bpy.context.view_layer.update()
    init=pull()
    report=native();data=observe();report['shapes']=shape()
    report.update(settings=init,world_mm=data,check=mode)
    if mode=='source':need(init==START,'Source settings differ')
    if mode=='answer':
        for k in 'LR':
            need(delta(data[k],GOAL[k])<=GATE,k+' outside 0.07 mm target')
    report['sweep']=0
    if trial:
        try:
            # All controls vary independently before two asymmetric end-stop poses.
            tests=[(0,-10,-4,8,10,12),(8,10,12,0,-10,-4)]
            for i,(a,b) in enumerate(LIMITS):
                for v in (a,b):
                    q=list(START);q[i]=v;tests.append(tuple(q))
            for q in tests:
                pose(q);observe();report['sweep']+=1
        finally:pose(init)
        need(init==pull() and data==observe(),'Restoration failed')
    return report

if __name__=='__main__':
    opt=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
    need(len(opt)==1,'Supply exactly one mode after --')
    result=run(opt[0])
    print('ORIEL PASS '+json.dumps(result,sort_keys=True),flush=True)
