"""Escena protagonista: bloque de travertino -> losas -> edificio -> anochecer.
uso: python torre.py {d|m} salida N inicio paso [spp] [escala%]"""
import sys,os,math,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from comun import *
W,D,NS,HS=4.3,3.3,7,.68
FL=.80; TH=.13
OFF=[(0,0),(.22,-.18),(-.24,.10),(.16,.16),(-.10,-.20),(.26,.06),(-.06,.0)]

def build():
    sc=reset(); S={}; rnd=random.Random(7)
    S['trav']=stone('trav',a=(.62,.49,.34),b_=(.40,.28,.17),c=(.78,.67,.52),bump=.45)
    deckm=stone('deck',a=(.60,.50,.38),b_=(.48,.38,.27),c=(.68,.59,.47),scale=.8,rough=.5,bump=.08,pores=False)
    bronze=plain('bronce',(.16,.10,.06),.35,.9); woodm=wood('madera'); white=plain('blanco',(.8,.77,.7),.7); dark=plain('oscuro',(.05,.05,.05),.5)
    sofa=plain('sofa',(.55,.50,.43),.9); gl=glass('vidrio'); rail=glass('baranda',(.9,.97,.96),1.4,.02); curtain=plain('cortina',(.85,.8,.72),.9)
    gre=leafmat('hojas',(.035,.09,.03),(.13,.22,.07)); jac=leafmat('jacaranda',(.20,.13,.46),(.42,.32,.70)); trunk=plain('tronco',(.10,.07,.05),.9)
    # losas
    t1=bpy.data.textures.new('tx','CLOUDS'); t1.noise_scale=.9; t1.noise_depth=5; t2=bpy.data.textures.new('ty','CLOUDS'); t2.noise_scale=.62; t2.noise_depth=6
    for q,bs in((t1,'VORONOI_F2_F1'),(t2,'VORONOI_F1')): q.noise_basis=bs; q.noise_scale*=1.5; q.noise_depth=3
    S['slabs']=[]; 
    for i in range(NS):
        o=box(f'losa{i}',-W/2,W/2,-D/2,D/2,i*HS,(i+1)*HS,S['trav']); s=o.modifiers.new('s','SUBSURF'); s.subdivision_type='SIMPLE'; s.levels=s.render_levels=5
        ds=[]
        for ax,tx in(('X',t1),('Y',t2),('Z',t1)):
            d=o.modifiers.new(ax,'DISPLACE'); d.texture=tx; d.direction=ax; d.texture_coords='LOCAL'; d.mid_level=.5; ds.append(d)
        b=o.modifiers.new('b','BEVEL'); b.width=.012; b.segments=1; b.limit_method='ANGLE'
        S['slabs'].append((o,ds,s,b))
    # pisos: grupo con escala z
    S['floors']=[]; S['lamps']=[]
    for i in range(NS-1):
        e=link(bpy.data.objects.new(f'piso{i}',None)); ox,oy=OFF[i]; ux,uy=OFF[i+1]
        x0=max(-W/2+ox,-W/2+ux)+.34; x1=min(W/2+ox,W/2+ux)-.34; y0=max(-D/2+oy,-D/2+uy)+.42; y1=min(D/2+oy,D/2+uy)-.25; h=FL-TH; obs=[]
        def A(o): o.parent=e; obs.append(o); return o
        A(box('g',x0,x1,y0,y0+.012,0,h,gl)); A(box('g',x0,x0+.012,y0,y1,0,h,gl)); A(box('g',x1-.012,x1,y0,y1,0,h,gl)); A(box('g',x0,x1,y1-.012,y1,0,h,gl))
        n=9
        for k in range(n+1): A(box('m',x0+(x1-x0)*k/n-.009,x0+(x1-x0)*k/n+.009,y0-.02,y0+.03,0,h,bronze))
        for k in range(6): 
            y=y0+(y1-y0)*k/5
            for xx in(x0,x1): A(box('m',xx-.02,xx+.02,y-.009,y+.009,0,h,bronze))
        A(box('nucleo',-.9+(i%2)*.3,.55+(i%2)*.3,.15,1.0,0,h,woodm)); 
        for cx in(x0+.35,x1-.35): A(cyl('col',cx,y0+.35,0,h,.055,white))
        # parasoles de bronce en un tramo distinto por piso
        side=i%3
        if side!=1:
            a,b=((x0,x0+(x1-x0)*.33) if side==0 else (x1-(x1-x0)*.33,x1)); 
            for k in range(16): 
                x=a+(b-a)*k/15; A(box('fin',x-.008,x+.008,y0-.16,y0-.05,0,h,woodm))
        # muebles
        sx=rnd.uniform(x0+.7,x1-1.2); A(box('sofa',sx,sx+.62,y0+.5,y0+.72,0,.13,sofa,.02)); A(box('resp',sx,sx+.62,y0+.68,y0+.76,.05,.25,sofa,.02)); A(box('mesa',sx+.15,sx+.45,y0+.25,y0+.4,0,.08,dark))
        A(box('cort',x1-.5,x1-.1,y0+.05,y0+.09,0,h,curtain))
        lm=plain(f'luz{i}',(1,.85,.6),.5,0,(1,.62,.30),0); A(box('luz',x0+.12,x1-.12,y0+.12,y1-.12,h-.035,h-.03,lm)); S['lamps'].append(lm)
        # baranda en el borde de la losa inferior
        bx0,bx1,by0=-W/2+ox+.04,W/2+ox-.04,-D/2+oy+.04
        A(box('b',bx0,bx1,by0,by0+.01,0,.24,rail)); A(box('b',bx0,bx0+.01,by0,D/2+oy-.04,0,.24,rail)); A(box('b',bx1-.01,bx1,by0,D/2+oy-.04,0,.24,rail))
        A(box('p',bx0,bx1,by0-.004,by0+.014,.24,.252,bronze)); 
        pl=[]
        for (px,py) in ((bx0+.16,by0+.16),(bx1-.16,by0+.16),(bx1-.16,by0+1.4),(bx0+.16,by0+1.7)):
            if rnd.random()<.82: 
                A(box('mac',px-.09,px+.09,py-.09,py+.09,0,.12,dark,.01)); r=rnd.uniform(.12,.2); pl.append((px,py,.12+r*.9,r,r,r*1.15))
        if pl: A(foliage('pl',pl,900,.035,gre,rnd))
        # cantero colgante sobre el borde
        cx=rnd.uniform(bx0+.8,bx1-.8); A(foliage('cuelga',[(cx+j*.16,by0-.015,.0+rnd.uniform(-.06,.05),.13,.05,.13) for j in range(-3,4)],900,.028,gre,rnd))
        S['floors'].append((e,obs))
    # terraza
    e=link(bpy.data.objects.new('terraza',None)); ob=[]
    def A(o): o.parent=e; ob.append(o); return o
    for x in(-1.2,-.4,.4,1.2):
        for y in(-.7,.9): A(box('pp',x-.02,x+.02,y-.02,y+.02,0,.55,bronze))
    for k in range(26): x=-1.35+2.7*k/25; A(box('pg',x-.012,x+.012,-.85,1.05,.55,.59,woodm))
    A(foliage('tr',[(-1.7,-1.1,.2,.28,.28,.26),(1.7,-1.0,.22,.3,.3,.3),(1.75,.6,.2,.25,.4,.25),(-1.75,.7,.2,.25,.4,.25)],2600,.04,gre,rnd)); S['roof']=(e,ob)
    # plataforma y pileta
    e=link(bpy.data.objects.new('base',None)); ob=[]
    X0,X1,Y0,Y1=-4.3,4.3,-3.9,2.6; px0,px1,py0,py1=-3.3,2.1,-3.35,-2.25
    hx,hy=2.0,1.5
    for q in((X0,X1,py1,-hy),(X0,X1,hy,Y1),(X0,-hx,-hy,hy),(hx,X1,-hy,hy),(X0,X1,Y0,py0),(X0,px0,py0,py1),(px1,X1,py0,py1)): A(box('deck',*q,-.16,0,deckm))
    pool=plain('azulejo',(.05,.42,.42),.3); pool.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(.03,.62,.60,1); S['pool']=pool
    A(box('fondo',px0,px1,py0,py1,-.158,-.15,pool))
    wm,n,l,b=mat('agua'); b.inputs['Base Color'].default_value=(.55,.93,.9,1); wm2=glass('agua2',(.55,.9,.88),1.33,.02)
    wn=wm2.node_tree.nodes; no=wn.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=5; bp=wn.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.12; wm2.node_tree.links.new(no.outputs[0],bp.inputs['Height'])
    for q in wn:
        if q.type=='BSDF_GLOSSY': wm2.node_tree.links.new(bp.outputs[0],q.inputs['Normal'])
    A(box('agua',px0,px1,py0,py1,-.0401,-.04,wm2))
    for k in range(4):
        x=2.55+k*.42; A(box('rep',x,x+.22,-3.2,-2.55,.08,.12,sofa,.01)); r=A(box('rr',x,x+.22,-2.56,-2.3,.1,.14,sofa,.01)); r.rotation_euler=(0,0,0)
    A(foliage('seto',[(x,2.2,.25,.4,.25,.32) for x in[-3.9+.6*j for j in range(14)]]+[(-3.95,y,.2,.24,.4,.28) for y in(-1.2,-.4,.4,1.2)]+[(3.95,y,.2,.24,.4,.28) for y in(-.8,0,.8,1.5)],9000,.05,gre,rnd))
    S['base']=(e,ob)
    # jacarandas
    S['trees']=[]
    for tx,ty,s,mm in((-3.35,-.9,1.0,jac),(3.3,-1.0,.86,jac),(3.45,1.3,1.1,gre),(-3.3,1.7,1.15,gre)):
        e=link(bpy.data.objects.new('arbol',None)); ob=[]; e.location=(tx,ty,0)
        A(cyl('t',0,0,0,1.0,.05,trunk,10)); 
        for k in range(5):
            a=k*1.257; c=A(cyl('r',0,0,0,.75,.022,trunk,8)); c.location=(0,0,.8); c.rotation_euler=(.65*math.sin(a),.65*math.cos(a),0)
        A(foliage('copa',[(0,0,1.75,.6,.6,.42)]+[(.5*math.cos(a*1.05),.5*math.sin(a*1.05),1.5+.12*(a%2),.42,.42,.3) for a in range(6)],5200,.042,mm,rnd)); S['trees'].append((e,ob,s))
    # piso que solo recibe sombra
    g=box('sombra',-30,30,-30,30,-.05,0,white); g.is_shadow_catcher=True; S['ground']=g
    # luz
    S['key']=area('sol',(-7,-8,9),(0,0,2),3.2,1500,(1,.9,.76)); S['fill']=area('rel',(9,-6,5),(0,0,2),6,350,(.75,.88,1)); S['rim']=area('contra',(4,9,7),(0,0,3),4,700,(1,.86,.7))
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; n=w.node_tree.nodes; l=w.node_tree.links; tc=n.new('ShaderNodeTexCoord'); sp=n.new('ShaderNodeSeparateXYZ'); r=n.new('ShaderNodeValToRGB'); l.new(tc.outputs['Generated'],sp.inputs[0])
    ma=n.new('ShaderNodeMath'); ma.operation='MULTIPLY_ADD'; ma.inputs[1].default_value=.5; ma.inputs[2].default_value=.5; l.new(sp.outputs[2],ma.inputs[0]); l.new(ma.outputs[0],r.inputs[0]); l.new(r.outputs[0],n['Background'].inputs[0])
    r.color_ramp.elements[0].position=.46; r.color_ramp.elements[1].position=.85; S['ramp']=r; S['bg']=n['Background']
    c=bpy.data.cameras.new('c'); S['cam']=link(bpy.data.objects.new('c',c)); sc.camera=S['cam']; return sc,S

def pose(S,t,mob):
    raw=1-ss(.10,.24,t)
    for i,(o,ds,su,be) in enumerate(S['slabs']):
        c=ss(.12+.012*i,.42+.02*i,t); thin=ss(.22+.01*i,.46+.015*i,t); sl=ss(.34+.015*i,.56+.015*i,t)
        top=(i+1)*HS; bot=lerp(i*HS,top-TH,thin); me=o.data
        for k in range(4): me.vertices[k].co.z=bot
        fin=TH*0+.0+i*FL        # cota final de la cara superior
        gap=c*(.16*(i-1)) if i else 0
        zt=lerp(top+gap,fin,ss(.30,.56,t)); o.location=(OFF[i][0]*sl,OFF[i][1]*sl,zt-top); me.update()
        rough=raw>.001; su.levels=su.render_levels=5 if rough else 0; be.show_render=not rough
        for q in ds: q.show_render=rough
        k=lerp(.0,.34,raw); ds[0].strength=k; ds[1].strength=k*.9; ds[2].strength=k*.5
    def grow(e,ob,v,axis='z',s=1):
        for q in ob: q.hide_render=v<.004
        e.scale=(s,s,max(v,.001)) if axis=='z' else (max(v,.001)*s,)*3
    for i,(e,ob) in enumerate(S['floors']): e.location=(0,0,i*FL); grow(e,ob,ss(.52+.022*i,.64+.022*i,t))
    e,ob=S['roof']; e.location=(0,0,(NS-1)*FL); grow(e,ob,ss(.68,.78,t))
    e,ob=S['base']; v=ss(.40,.58,t)
    for q in ob: q.hide_render=v<.01
    e.scale=(lerp(.5,1,v),lerp(.42,1,v),1); e.location=(0,0,lerp(-.17,0,ss(.38,.44,t)))
    S['ground'].location.z=lerp(-.05,-.30,ss(.2,.42,t))
    for j,(e,ob,s) in enumerate(S['trees']): e.location.z=-.135; grow(e,ob,ss(.58+.03*j,.76+.03*j,t),'a',s)
    n=ss(.76,.97,t); g=ss(.12,.6,t)
    S['key'].data.energy=lerp(1700,90,n); S['key'].data.color=lerp3((1,.90,.76),(.55,.62,1),n); S['fill'].data.energy=lerp(220,170,n); S['rim'].data.energy=lerp(700,170,n); S['rim'].data.color=lerp3((1,.86,.7),(1,.62,.45),n)
    S['bg'].inputs[1].default_value=lerp(.75,.42,n); e=S['ramp'].color_ramp.elements
    e[0].color=(*lerp3((.95,.88,.78),(.55,.36,.32),n),1); e[1].color=(*lerp3((.55,.72,.85),(.05,.10,.26),n),1)
    for i,m in enumerate(S['lamps']):
        k=ss(.74+.026*((i*5)%6),.82+.026*((i*5)%6),t); m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=max(.05,(.25+k*7.5)*ss(.60+.022*i,.66+.022*i,t))
    S['pool'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=lerp(.15,1.5,ss(.78,.95,t))
    az=math.radians(lerp(-128,-62,ss(-.15,1.1,t))); el=math.radians(lerp(9,13,g)); z=lerp(2.30,1.95,ss(.4,.7,t))
    dist=lerp(15.5,22.5,ss(.16,.62,t)) if not mob else lerp(20,27,ss(.16,.62,t)); c=S['cam']; c.data.lens=70 if not mob else 78
    p=Vector((dist*math.cos(el)*math.cos(az),dist*math.cos(el)*math.sin(az),z+dist*math.sin(el))); c.location=p; c.rotation_euler=(Vector((0,-.35*g,z))-p).to_track_quat('-Z','Y').to_euler()

if __name__=='__main__':
    kind,out,N,a,st=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); spp=int(sys.argv[6]) if len(sys.argv)>6 else 48; esc=int(sys.argv[7]) if len(sys.argv)>7 else 100
    mob=kind=='m'; sc,S=build(); cycles(sc,*((720,1080) if mob else (1160,1040)),spp); sc.render.resolution_percentage=esc; os.makedirs(out,exist_ok=True)
    import time
    for f in range(a,N,st):
        q=f'{out}/{f:03d}.png'
        if os.path.exists(q): continue
        t0=time.time(); pose(S,f/(N-1),mob); sc.render.filepath=os.path.abspath(q); bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-t0,1),flush=True)
