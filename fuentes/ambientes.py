"""Imagenes fijas: ambientes y proyectos. uso: python ambientes.py nombre salida.png [escala] [spp]"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import comun, torre; from comun import *
def sky(sc,lo,hi,st):
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; n=w.node_tree.nodes; l=w.node_tree.links; tc=n.new('ShaderNodeTexCoord'); sp=n.new('ShaderNodeSeparateXYZ'); r=n.new('ShaderNodeValToRGB')
    l.new(tc.outputs['Generated'],sp.inputs[0]); l.new(sp.outputs[2],r.inputs[0]); l.new(r.outputs[0],n['Background'].inputs[0]); r.color_ramp.elements[0].position=.0; r.color_ramp.elements[1].position=.42; r.color_ramp.interpolation='EASE'
    r.color_ramp.elements[0].color=(*lo,1); r.color_ramp.elements[1].color=(*hi,1); n['Background'].inputs[1].default_value=st
def cam(sc,p,t,lens,shift=0):
    c=bpy.data.cameras.new('c'); o=link(bpy.data.objects.new('c',c)); sc.camera=o; c.lens=lens; c.shift_y=shift; o.location=p; o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler(); return o
def mats():
    return dict(trav=stone('t',a=(.60,.48,.34),b_=(.42,.31,.20),c=(.72,.61,.47),bump=.12,rough=.35,scale=.7),wood=wood('w'),br=plain('b',(.16,.10,.06),.3,.9),wh=plain('wh',(.72,.69,.63),.8),con=stone('c',a=(.42,.39,.35),b_=(.34,.31,.28),c=(.5,.47,.42),scale=.35,pores=False,bump=.05,rough=.7),
      fab=plain('f',(.52,.46,.38),.95),dark=plain('d',(.04,.04,.04),.5),gl=glass('g'),gre=leafmat('h',(.02,.07,.02),(.12,.24,.06)),jac=leafmat('j',(.20,.13,.46),(.42,.32,.70)),warm=plain('l',(1,1,1),.5,0,(1,.62,.32),14),tr=plain('tr',(.1,.07,.05),.9))
def water(col,emit):
    m=glass('agua',col,1.33,.0); n=m.node_tree.nodes; l=m.node_tree.links; no=n.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=1.6; no.inputs['Detail'].default_value=2; tc=n.new('ShaderNodeTexCoord'); l.new(tc.outputs['Object'],no.inputs['Vector'])
    bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.10; l.new(no.outputs[0],bp.inputs['Height'])
    for q in n:
        if q.type=='BSDF_GLOSSY': l.new(bp.outputs[0],q.inputs['Normal'])
    f=plain('fondo',(.05,.38,.38),.4,0,(.03,.55,.53),emit); return m,f
def palms(x0,x1,y0,y1,n,m,rnd):
    """hojas largas tropicales"""
    v=[];f=[]
    for _ in range(n):
        x,y=rnd.uniform(x0,x1),rnd.uniform(y0,y1); hh=rnd.uniform(.5,2.3)
        for k in range(rnd.randint(7,12)):
            a=rnd.uniform(0,6.28); L=rnd.uniform(.7,1.5); w=rnd.uniform(.09,.2); dx,dy=math.cos(a),math.sin(a); up=rnd.uniform(.4,1.2); pr=None
            for s in range(7):
                u=s/6; r=L*u; z=hh+up*u-1.35*up*u*u; ww=w*math.sin(math.pi*min(.98,.12+u*.88)); p=(x+dx*r,y+dy*r); i=len(v)
                v+=[(p[0]-dy*ww,p[1]+dx*ww,z+.04),(p[0],p[1],z-.03),(p[0]+dy*ww,p[1]-dx*ww,z+.04)]
                if pr is not None: f+=[(pr,pr+1,i+1,i),(pr+1,pr+2,i+2,i+1)]
                pr=i
    me=bpy.data.meshes.new('p'); me.from_pydata(v,[],f); me.materials.append(m); me.shade_smooth(); return link(bpy.data.objects.new('p',me))
def sofa(x,y,w,d,M,rot=0,z=0):
    e=link(bpy.data.objects.new('s',None)); L=[box('a',0,w,0,d,.12,.40,M['fab'],.04,3,True),box('b',0,w,d-.2,d,.35,.78,M['fab'],.06,3,True),box('p',.05,w-.05,.05,d-.05,.04,.12,M['dark'])]
    n=max(1,round(w/.85))
    for i in range(n): L+=[box('c',w*i/n+.02,w*(i+1)/n-.02,.02,d-.22,.38,.52,M['fab'],.05,3,True)]
    for q in L: q.parent=e
    e.location=(x,y,z); e.rotation_euler=(0,0,rot); return e
def lounger(x,y,M,rot=0):
    e=link(bpy.data.objects.new('l',None)); L=[box('a',0,.62,0,1.35,.24,.30,M['wood']),box('m',.03,.59,0,1.33,.30,.37,M['fab'],.02)]
    r=[box('b',0,.62,0,.72,0,.05,M['wood']),box('m',.03,.59,0,.70,.05,.12,M['fab'],.02)]
    for q in r: q.location=(0,1.35,.25); q.rotation_euler=(.75,0,0)
    for q in L+r+[box('p',a,a+.05,b,b+.05,0,.24,M['wood']) for a in(.03,.54) for b in(.1,1.25)]: q.parent=e
    e.location=(x,y,0); e.rotation_euler=(0,0,rot)

def pileta(sc):
    M=mats(); rnd=random.Random(3); wm,f=water((.45,.88,.86),.55); L=26
    box('f',-2.6,2.2,0,L,-1.5,-1.45,f); box('a',-2.6,2.2,0,L,-.12,-.1199,wm)
    for q in((-6,-2.6,-4,L+3),(2.2,4.2,-4,L+3),(-2.6,2.2,L,L+3)): box('piso',*q,-1.5,0,M['trav'])
    box('pared',-6.3,-6,-4,L+3,-.1,3.6,M['trav']); box('fin',-6,4.3,L+3,L+3.2,0,3.6,M['trav']); box('techo',-6.3,4.4,-4,L+3,3.6,3.8,M['wh']); box('garg',-5.98,-5.9,-4,L+3,3.45,3.5,M['warm']); box('zoc',-5.98,-5.94,-4,L+3,.03,.06,M['warm'])
    box('viga',-3.1,-2.8,-4,L+3,3.25,3.6,M['wh'])
    for y in range(1,27,5): cyl('col',-3.0,y+.5,0,3.6,.27,M['con'],48)
    for y in range(-3,30,2): box('m',4.18,4.26,y-.03,y+.03,0,3.6,M['br'])
    box('v',4.2,4.215,-4,L+3,0,3.6,M['gl'])
    palms(5.1,8.5,-3,L+4,170,M['gre'],rnd); palms(5,6,-3,L+4,70,M['gre'],rnd); box('t',4.3,30,-10,50,-.2,-.1,M['gre'])
    foliage('fondo',[(10,y,2.4,1.6,1.6,2.6) for y in range(-2,34,2)],26000,.16,M['gre'],rnd)
    for y in range(3,24,2): lounger(-4.95,y+.2,M,-math.pi/2) if False else lounger(-4.6,y,M,math.pi/2)
    sky(sc,(.95,.72,.55),(.35,.52,.72),1.6); area('s',(16,4,12),(0,10,0),5,5200,(1,.86,.7)); area('c',(-1,8,3.5),(-1,8,0),4,110,(1,.75,.5)); area('c2',(-1,20,3.5),(-1,20,0),4,110,(1,.75,.5))
    for o in sc.objects:
        if o.type=='LIGHT': o.visible_glossy=False
    cam(sc,(-.55,-3.2,1.55),(-.75,12,1.05),21)
def lobby(sc):
    M=mats(); rnd=random.Random(5); L=16
    box('p',-3,3.2,-3,L,-.1,0,M['trav']); box('t',-3,3.2,-3,L,3.4,3.6,M['wh']); box('i',-3.2,-3,-3,L,0,3.4,M['trav'])
    for k in range(95): box('lst',3.05,3.2,-3+k*.2,-2.88+k*.2,0,3.4,M['wood'])
    box('d',3.2,3.3,-3,L,0,3.4,M['dark']); box('fond',-3,-1.2,L,L+.2,0,3.4,M['trav']); box('fond',1.4,3.2,L,L+.2,0,3.4,M['trav'])
    box('g',-2.98,-2.9,-3,L,3.28,3.32,M['warm']); box('g',2.95,3.02,-3,L,.02,.05,M['warm'])
    for y in(2,6,10,14): box('l',-.9,1.1,y,y+.06,3.38,3.399,M['warm'])
    palms(-1.6,1.8,L+1.6,L+5,60,M['gre'],rnd); foliage('f',[(x,L+6,2,1.4,1,2.4) for x in range(-4,6,2)],9000,.14,M['gre'],rnd)
    box('mac',-2.6,-1.5,5,8,0,.45,M['con'],.03); palms(-2.4,-1.7,5.3,7.7,9,M['gre'],rnd)
    b=box('rec',1.1,2.5,8.4,11.2,0,1.05,M['trav'],.03); sofa(2.5,2.6,2.0,.85,M,-math.pi/2-.0) ; box('ms',.35,1.05,1.2,1.9,.0,.34,M['con'],.03)
    sky(sc,(.95,.80,.64),(.45,.62,.80),1.7); area('s',(6,L+12,9),(0,8,0),3,5200,(1,.84,.66)); area('r',(0,2,3.3),(0,2,0),3,130,(1,.76,.52)); area('r',(0,9,3.3),(0,9,0),3,110,(1,.76,.52))
    for o in sc.objects:
        if o.type=='LIGHT': o.visible_glossy=False
    sc.view_settings.exposure=-.35
    cam(sc,(-.35,-2.7,1.5),(.02,10,1.32),24)
def terraza(sc):
    M=mats(); rnd=random.Random(9)
    box('p',-5,5,-4,3.2,-.2,0,M['trav']); box('t',-5,5,-4,.6,3,3.25,M['wh'])
    for k in range(48): box('ls',-5+k*.21,-4.9+k*.21,-4,.55,2.94,3,M['wood'])
    for x in(-4.9,4.9): cyl('c',x*.72,.2,0,3,.13,M['con'],40)
    box('b',-5,5,3.1,3.115,0,1.05,M['gl']); box('b',-5,5,3.09,3.125,1.05,1.075,M['br'])
    sofa(-3.4,.9,2.7,.95,M,0); sofa(2.95,-.8,1.9,.9,M,-math.pi/2-.25+math.pi); box('ms',-1.0,.5,-.75,.1,0,.32,M['con'],.03); box('ms2',.0,.9,-.3,.4,0,.42,M['wood'],.03)
    box('alf',-3.6,2.6,-1.7,1.2,.0,.015,plain('alf',(.42,.36,.29),1))
    for x in(-4.5,4.3): box('mac',x-.35,x+.35,1.9,2.7,0,.6,M['con'],.03); foliage('oli',[(x+rnd.uniform(-.5,.5),2.3+rnd.uniform(-.4,.4),rnd.uniform(1.3,2.2),rnd.uniform(.2,.42),rnd.uniform(.2,.4),rnd.uniform(.15,.3)) for _ in range(12)],3000,.075,M['gre'],rnd); cyl('tr',x,2.3,.5,1.4,.04,M['tr'],8)
    for x in(-2.2,-.7,.8,2.3): box('l',x,x+.06,-3.5,.4,2.93,2.945,M['warm'])
    box('rio',-400,400,30,900,-30.1,-30,plain('rio',(.10,.14,.17),.12)); box('tierra',-400,400,4,170,-31,-30.05,plain('ti',(.03,.045,.03),1))
    foliage('bosque',[(rnd.uniform(-70,70),rnd.uniform(18,120),-28+rnd.uniform(0,2),4,4,3.4) for _ in range(210)],62000,.9,M['gre'],rnd)
    foliage('jac',[(rnd.uniform(-45,45),rnd.uniform(20,70),-26.5,3,3,2.6) for _ in range(26)],9000,.7,M['jac'],rnd)
    ed=plain('ed',(.13,.13,.17),.8); w2=plain('ve',(1,.7,.4),.5,0,(1,.62,.3),3)
    for k in range(46):
        x=rnd.uniform(-120,120); y=rnd.uniform(150,185); h=rnd.uniform(6,34); a=rnd.uniform(4,9); box('e',x,x+a,y,y+8,-31,-31+h,ed)
        for _ in range(int(h*1.1)): u=rnd.uniform(0,a-.8); z=-31+rnd.uniform(1,h-1); box('v',x+u,x+u+.4,y-.05,y,z,z+.28,w2)
    sky(sc,(1.0,.46,.26),(.10,.19,.42),.9); area('r',(0,-1.5,2.85),(0,-.5,0),3.5,170,(1,.72,.45)); area('k',(-9,16,6),(0,0,1),5,900,(1,.6,.4))
    cam(sc,(.3,-3.9,1.62),(-.1,6,1.18),22)
def torre_en(sc_,ns,w,d,t,p,tg,lens,lo,hi,st):
    torre.NS=ns; torre.W=w; torre.D=d; r=random.Random(ns); torre.OFF=[(0,0)]+[(r.uniform(-.28,.28),r.uniform(-.2,.2)) for _ in range(ns)]
    sc,S=torre.build(); torre.pose(S,1,False); M=mats()
    n=S['lamps']
    for m in n: m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=7 if t>.5 else 3
    S['key'].data.energy=lerp(2600,120,t); S['key'].data.color=lerp3((1,.88,.72),(.6,.65,1),t); S['fill'].data.energy=300; S['rim'].data.energy=lerp(700,260,t)
    S['ground'].is_shadow_catcher=False; S['ground'].data.materials.clear(); S['ground'].data.materials.append(plain('cesped',(.05,.08,.035),1)); S['ground'].location.z=-.17; S['ground'].scale=(20,20,1); sky(sc,lo,hi,st)
    rnd=random.Random(2); foliage('arb',[(rnd.uniform(-14,14),rnd.uniform(4.5,12),rnd.uniform(.5,1.4),1.1,1.0,1.1) for _ in range(60)]+[(rnd.uniform(-34,34),rnd.uniform(13,24),rnd.uniform(.3,1.6),1.9,1.4,1.5) for _ in range(90)],110000,.1,M['gre'],rnd)
    foliage('arj',[(rnd.uniform(-10,10),rnd.uniform(3.8,6),rnd.uniform(1.2,1.8),.8,.8,.6) for _ in range(7)],9000,.06,M['jac'],rnd)
    foliage('bajo',[(rnd.uniform(-9,9),rnd.uniform(3.0,3.8),.1,.7,.4,.4) for _ in range(26)]+[(sg*rnd.uniform(4.6,7),rnd.uniform(-3.5,3),.05,.6,.6,.4) for sg in(-1,1) for _ in range(12)],26000,.06,M['gre'],rnd)
    cam(sc,p,tg,lens); return sc
R={'pileta':(1600,900),'lobby':(1000,1250),'terraza':(1600,900),'bosques':(1400,1050),'rio':(1000,1300),'pasaje':(1400,1050),'detalle':(1400,1050)}
if __name__=='__main__':
    k,out=sys.argv[1],sys.argv[2]; esc=int(sys.argv[3]) if len(sys.argv)>3 else 100; spp=int(sys.argv[4]) if len(sys.argv)>4 else 80
    dusk=((.95,.50,.34),(.10,.16,.34),.75); day=((.86,.86,.82),(.32,.52,.74),1.1)
    if k=='bosques': sc=torre_en(None,7,4.3,3.3,1,(4.9,-11.6,.9),(-.1,0,2.35),36,*dusk)
    elif k=='rio': sc=torre_en(None,12,3.6,3.0,.75,(-6.0,-13.4,.8),(0,0,4.6),37,*dusk)
    elif k=='pasaje': sc=torre_en(None,4,5.2,3.4,0,(-5.0,-9.4,1.15),(.1,0,1.45),38,*day)
    elif k=='detalle': sc=torre_en(None,7,4.3,3.3,.85,(3.4,-6.6,3.9),(.15,-1,2.5),48,*dusk)
    else: sc=reset(); globals()[k](sc)
    cycles(sc,*R[k],spp); sc.render.film_transparent=False; sc.render.resolution_percentage=esc; sc.render.image_settings.color_mode='RGB'; sc.render.filepath=os.path.abspath(out); sc.render.threads_mode='AUTO'; bpy.ops.render.render(write_still=True)
