"""Utilidades compartidas de Blender para la demo Cantera."""
import bpy, math, random
from mathutils import Vector

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    return bpy.context.scene

def cycles(sc, w, h, spp):
    sc.render.engine='CYCLES'; c=sc.cycles
    c.device='CPU'; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.03
    c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'
    c.max_bounces=6; c.diffuse_bounces=3; c.glossy_bounces=3; c.transmission_bounces=4; c.transparent_max_bounces=12
    c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=4
    sc.render.resolution_x=w; sc.render.resolution_y=h; sc.render.resolution_percentage=100
    sc.render.film_transparent=True; sc.render.use_persistent_data=True
    sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'
    sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'

def mat(name):
    m=bpy.data.materials.new(name); m.use_nodes=True
    n=m.node_tree.nodes; return m,n,m.node_tree.links,n['Principled BSDF']

def plain(name,col,rough=.5,metal=0,emit=None,es=0):
    m,n,l,b=mat(name); b.inputs['Base Color'].default_value=(*col,1)
    b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if emit: b.inputs['Emission Color'].default_value=(*emit,1); b.inputs['Emission Strength'].default_value=es
    return m

def stone(name,a=(.80,.71,.58),b_=(.60,.49,.36),c=(.90,.84,.74),scale=1,rough=.55,bump=.25,pores=True):
    """Travertino: vetas horizontales, bandas anchas y poros alargados."""
    m,n,l,b=mat(name)
    tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.55*scale,.55*scale,5*scale)
    l.new(tc.outputs['Object'],mp.inputs[0])
    n1=n.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=1.1; n1.inputs['Detail'].default_value=9; n1.inputs['Roughness'].default_value=.62; n1.inputs['Distortion'].default_value=.5
    l.new(mp.outputs[0],n1.inputs['Vector'])
    r=n.new('ShaderNodeValToRGB'); e=r.color_ramp.elements
    e[0].position=.32; e[0].color=(*b_,1); e[1].position=.68; e[1].color=(*c,1); k=e.new(.5); k.color=(*a,1)
    l.new(n1.outputs[0],r.inputs[0])
    mp2=n.new('ShaderNodeMapping'); mp2.inputs['Scale'].default_value=(5*scale,5*scale,26*scale); l.new(tc.outputs['Object'],mp2.inputs[0])
    n2=n.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=1.4; n2.inputs['Detail'].default_value=4; l.new(mp2.outputs[0],n2.inputs['Vector'])
    p=n.new('ShaderNodeValToRGB'); p.color_ramp.elements[0].position=.30; p.color_ramp.elements[0].color=(.35,.27,.2,1); p.color_ramp.elements[1].position=.37; p.color_ramp.elements[1].color=(1,1,1,1)
    l.new(n2.outputs[0],p.inputs[0])
    mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=.8 if pores else .15
    l.new(r.outputs[0],mx.inputs[6]); l.new(p.outputs[0],mx.inputs[7]); l.new(mx.outputs[2],b.inputs['Base Color'])
    ad=n.new('ShaderNodeMath'); ad.operation='ADD'; l.new(n1.outputs[0],ad.inputs[0]); l.new(p.outputs[0],ad.inputs[1])
    bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.03
    l.new(ad.outputs[0],bp.inputs['Height']); l.new(bp.outputs[0],b.inputs['Normal']); b.inputs['Roughness'].default_value=rough
    return m

def wood(name,a=(.30,.17,.09),b_=(.42,.26,.14)):
    m,n,l,b=mat(name); tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(9,.7,9); l.new(tc.outputs['Object'],mp.inputs[0])
    t=n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=1.6; t.inputs['Detail'].default_value=6; l.new(mp.outputs[0],t.inputs['Vector'])
    r=n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[0].color=(*a,1); r.color_ramp.elements[1].position=.65; r.color_ramp.elements[1].color=(*b_,1)
    l.new(t.outputs[0],r.inputs[0]); l.new(r.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.45; return m

def glass(name,tint=(.86,.95,.94),ior=1.45,extra=.04):
    """Vidrio fino: transparente + reflejo Fresnel, sin ruido de refraccion."""
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; n.clear()
    o=n.new('ShaderNodeOutputMaterial'); t=n.new('ShaderNodeBsdfTransparent'); t.inputs[0].default_value=(*tint,1)
    g=n.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.02
    f=n.new('ShaderNodeFresnel'); 
    ge=n.new('ShaderNodeNewGeometry'); iv=n.new('ShaderNodeMath'); iv.operation='MULTIPLY_ADD'; iv.inputs[1].default_value=1/ior-ior; iv.inputs[2].default_value=ior
    l.new(ge.outputs['Backfacing'],iv.inputs[0]); l.new(iv.outputs[0],f.inputs[0]); a=n.new('ShaderNodeMath'); a.inputs[1].default_value=extra
    x=n.new('ShaderNodeMixShader'); l.new(f.outputs[0],a.inputs[0]); l.new(a.outputs[0],x.inputs[0]); l.new(t.outputs[0],x.inputs[1]); l.new(g.outputs[0],x.inputs[2]); l.new(x.outputs[0],o.inputs[0]); return m

def leafmat(name,a,b_):
    m,n,l,b=mat(name); i=n.new('ShaderNodeObjectInfo'); g=n.new('ShaderNodeNewGeometry'); r=n.new('ShaderNodeValToRGB')
    r.color_ramp.elements[0].color=(*a,1); r.color_ramp.elements[1].color=(*b_,1); l.new(g.outputs['Random Per Island'],r.inputs[0]); l.new(r.outputs[0],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=.5; b.inputs['Transmission Weight'].default_value=0; b.inputs['Subsurface Weight'].default_value=0; return m

def link(o,col=None): (col or bpy.context.scene.collection).objects.link(o); return o

def box(name,x0,x1,y0,y1,z0,z1,m,bevel=0,seg=2,smooth=False):
    v=[(x,y,z) for z in(z0,z1) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))]
    f=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); me.materials.append(m); o=link(bpy.data.objects.new(name,me))
    if bevel:
        b=o.modifiers.new('b','BEVEL'); b.width=bevel; b.segments=seg
        if smooth: me.shade_smooth()
    return o

def cyl(name,x,y,z0,z1,r,m,n=24):
    v=[];f=[]
    for z in(z0,z1): v+=[(x+r*math.cos(2*math.pi*i/n),y+r*math.sin(2*math.pi*i/n),z) for i in range(n)]
    f=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))]
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); me.materials.append(m); return link(bpy.data.objects.new(name,me))

def foliage(name,blobs,count,size,m,rnd,flat=.5):
    """Nube de hojas: cada hoja es un rombo doblado. blobs=[(x,y,z,rx,ry,rz)]"""
    v=[];f=[]; tot=sum(b[3]*b[4] for b in blobs)
    for bx,by,bz,rx,ry,rz in blobs:
        for _ in range(int(count*rx*ry/tot)):
            d=Vector((rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(0,1))).normalized(); q=rnd.random()**.28
            p=Vector((bx+d.x*rx*q,by+d.y*ry*q,bz+d.z*rz*q))
            nrm=(d+Vector((rnd.gauss(0,flat),rnd.gauss(0,flat),rnd.gauss(.3,flat)))).normalized()
            t=nrm.cross(Vector((rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(0,1)))).normalized(); s=nrm.cross(t); z=size*rnd.uniform(.6,1.3)
            i=len(v); v+=[p-t*z,p+s*z*.38+nrm*z*.12,p+t*z,p-s*z*.38+nrm*z*.12]; f+=[(i,i+1,i+2),(i,i+2,i+3)]
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(a) for a in v],[],f); me.materials.append(m); return link(bpy.data.objects.new(name,me))

def area(name,loc,target,size,power,col):
    d=bpy.data.lights.new(name,'AREA'); d.size=size; d.energy=power; d.color=col; o=link(bpy.data.objects.new(name,d)); o.location=loc
    o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o

def ss(a,b,x):
    t=max(0,min(1,(x-a)/(b-a))); return t*t*(3-2*t)
def lerp(a,b,t): return a+(b-a)*t
def lerp3(a,b,t): return tuple(lerp(p,q,t) for p,q in zip(a,b))
