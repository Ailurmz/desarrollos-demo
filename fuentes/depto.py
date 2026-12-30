"""Maqueta cenital de departamento. uso: python depto.py ambientes(2|3|4) piso(travertino|roble|basalto) salida [escala] [spp]"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from comun import *
from ambientes import sofa
def main(n,fin,out,esc=100,spp=48):
    sc=reset(); rnd=random.Random(4); cycles(sc,1280,960,spp); sc.render.resolution_percentage=esc
    M=dict(fab=plain('f',(.46,.41,.34),.95),dark=plain('d',(.05,.05,.05),.5))
    fl={'travertino':lambda:stone('p',a=(.60,.48,.34),b_=(.44,.33,.22),c=(.70,.60,.46),scale=.6,bump=.05,rough=.35),'roble':lambda:wood('p',(.27,.15,.07),(.42,.26,.13)),'basalto':lambda:stone('p',a=(.085,.09,.095),b_=(.045,.05,.055),c=(.15,.155,.16),scale=.5,bump=.04,rough=.4,pores=False)}[fin]()
    wall=plain('w',(.74,.71,.65),.8); cap=plain('cap',(.055,.075,.075),.7); wd=wood('m'); br=plain('b',(.2,.12,.06),.3,.9); gl=glass('g'); gre=leafmat('h',(.03,.09,.03),(.14,.25,.08)); jac=leafmat('j',(.20,.13,.46),(.42,.32,.70))
    bedm=plain('s',(.72,.69,.63),.95); mant=plain('mn',(.05,.20,.20),.95); rug=plain('r',(.50,.44,.36),1); sto=stone('st',a=(.60,.48,.34),b_=(.42,.31,.20),c=(.72,.61,.47),bump=.06,rough=.3); wat=plain('wt',(.75,.75,.72),.2)
    LW=5.6; BW=3.5; D=6.8; W=LW+BW*(n-1); x0=-W/2; H=1.15; T=.14
    def wl(a,b,c,d,h=H): box('w',a,b,c,d,0,h,wall); box('c',a,b,c,d,h,h+.012,cap)
    box('piso',x0,x0+W,-1.9,D,-.22,0,fl)
    wl(x0-T,x0,-.0,D+T); wl(x0+W,x0+W+T,0,D+T); wl(x0,x0+W,D,D+T)
    # frente vidriado y terraza
    box('v',x0,x0+W,0,.02,0,H,gl); k=int(W/1.15)
    for i in range(k+1): box('m',x0+W*i/k-.03,x0+W*i/k+.03,-.03,.05,0,H,br)
    box('bz',x0-T,x0+W+T,-1.9,-1.885,0,.95,gl); box('bp',x0-T,x0+W+T,-1.91,-1.87,.95,.98,br); 
    for x in(x0-T,x0+W+T-.015): box('bz',x,x+.015,-1.9,0,0,.95,gl)
    # living y cocina
    box('alf',x0+.7,x0+4.1,.7,3.3,0,.02,rug); sofa(x0+.9,2.4,2.7,.95,M); sofa(x0+4.55,.9,1.0,.9,M,math.pi/2+.0)
    box('ms',x0+1.5,x0+2.8,1.15,1.85,0,.34,sto,.03); box('tv',x0+.0,x0+.42,.9,3.1,0,.45,wd,.01)
    box('isla',x0+1.1,x0+3.7,4.55,5.4,0,.9,sto,.02); box('coc',x0+.0,x0+4.4,D-.62,D,0,.9,wd); box('mes',x0,x0+4.4,D-.64,D,.9,.95,sto); box('hel',x0+4.4,x0+5.1,D-.66,D,0,H-.01,M['dark'])
    for i in range(3): cyl('bq',x0+1.6+i*.8,4.2,0,.65,.17,wd)
    # dormitorios
    for j in range(n-1):
        a=x0+LW+BW*j; b=a+BW; wl(a,a+T,0,3.0); wl(a,a+T,3.9,D); wl(a,a+.2,4.3-.0,4.3+T); wl(a+1.1,b,4.3,4.3+T)
        cx=(a+b)/2+.07; bx=1.8 if j==n-2 else 1.5
        box('cab',cx-bx/2-.35,cx+bx/2+.35,4.18,4.3,0,1.0,wd); box('sm',cx-bx/2,cx+bx/2,2.15,4.18,.08,.30,wd); box('col',cx-bx/2+.02,cx+bx/2-.02,2.17,4.16,.30,.52,bedm,.05,3,True); box('mn',cx-bx/2-.02,cx+bx/2+.02,2.13,3.15,.33,.56,mant,.04,3,True)
        for q in(-1,1): box('al',cx+q*bx/4-.33,cx+q*bx/4+.33,3.62,4.08,.5,.66,bedm,.07,3,True); box('mz',cx+q*(bx/2+.28)-.2,cx+q*(bx/2+.28)+.2,3.8,4.16,0,.42,sto,.01)
        box('al',a+.5,b-.35,.8,2.6,0,.018,rug)
        box('ba',b-.95,b-.12,4.62,6.3,0,.55,wat,.09,4,True); box('ag',b-.84,b-.23,4.75,6.17,.553,.556,plain('a',(.25,.6,.6),.1)); box('van',a+.3,a+1.9,D-.5,D,.3,.85,wd); box('vt',a+.28,a+1.92,D-.52,D,.85,.9,sto); cyl('pil',a+1.1,D-.27,.9,1.0,.18,wat)
    # terraza
    for i in range(n): sofa(x0+1.0+i*3.4,-1.0,1.5,.7,M,0)
    pl=[]; 
    for x in [x0+.35,x0+W-.35]+[x0+LW+BW*j for j in range(n-1)]: box('mac',x-.25,x+.25,-1.75,-1.25,0,.45,M['dark'],.02); pl+=[(x+rnd.uniform(-.15,.15),-1.5+rnd.uniform(-.1,.1),.8+rnd.uniform(-.1,.35),.3,.28,.28) for _ in range(4)]
    foliage('pl',pl,5200,.075,gre,rnd); foliage('pj',[(x0+5.1,3.7,1.0,.32,.32,.35),(x0+5.1,3.8,1.3,.25,.25,.25)],1100,.075,gre,rnd); cyl('mc',x0+5.1,3.75,0,.45,.22,sto)
    g=box('so',-60,60,-60,60,-.4,-.22,wall); g.is_shadow_catcher=True
    area('k',(-9,-7,12),(0,2,0),2.2,2600,(1,.87,.70)); area('f',(9,-4,9),(0,2,0),7,700,(.75,.88,1))
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.8,.88,.92,1); w.node_tree.nodes['Background'].inputs[1].default_value=.45
    c=bpy.data.cameras.new('c'); o=link(bpy.data.objects.new('c',c)); sc.camera=o; c.lens=70; dist={2:30.5,3:36,4:43}[n]
    tg=Vector((0,2.1,0)); az=math.radians(-63); el=math.radians(50); p=tg+dist*Vector((math.cos(el)*math.cos(az),math.cos(el)*math.sin(az),math.sin(el))); o.location=p; o.rotation_euler=(tg-p).to_track_quat('-Z','Y').to_euler()
    sc.render.filepath=os.path.abspath(out); bpy.ops.render.render(write_still=True)
if __name__=='__main__': main(int(sys.argv[1]),sys.argv[2],sys.argv[3],*(int(a) for a in sys.argv[4:]))
