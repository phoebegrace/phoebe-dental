"""A bright treatment room: the chair, the lamp, cabinetry and a wall of soft daylight."""
import sys, json; sys.path.insert(0,__file__.rsplit('/',1)[0])
from lib import *
from bpy_extras.object_utils import world_to_camera_view
def terrazzo():
    m=Mat('terrazzo','#f6f5f2',.3); v=m.node('TexVoronoi'); v.inputs['Scale'].default_value=26; m.link(m.coord(),v.inputs['Vector']); sp=m.node('SeparateColor'); m.link(v.outputs['Color'],sp.inputs[0])
    chips=m.ramp(sp.outputs[0],[(0.,'#f6f5f2'),(.5,'#cfe4fb'),(.68,'#fbd3e3'),(.86,'#d9dbe0')]); chips.node.color_ramp.interpolation='CONSTANT'
    core=m.ramp(v.outputs['Distance'],[(.2,1.),(.26,0.)]); m.link(m.mix('#f6f5f2',chips,core,'MIX'),m.b.inputs['Base Color']); return m.m
def build():
    s=reset(); W,D,H=6.4,5.4,2.95
    wall=plaster('#f6f4f0'); lac=Mat('lacquer','#fbfbfb',.22); lac.set('Coat Weight',.5); lac=lac.m; uph=Mat('seat','#a9cdf2',.4); uph.set('Coat Weight',.25); uph.set('Sheen Weight',.2); uph=uph.m
    pinkm=Mat('pink','#f5b6cf',.45); pinkm.set('Coat Weight',.2); pinkm=pinkm.m; chrome=metal('#dfe3e8',.14); oak=wood('#d9c3a3','#bfa580',1.,'x',.4); top=marble('#f7f6f3','#c9c6c0',1.6,.2,.25); opal=Mat('opal','#ffffff',.3); opal.set('Emission Color',hexc('#fff4e8')); opal.set('Emission Strength',1.6); opal=opal.m
    box(W/2,D/2-1,-.1,W+.4,D+2.6,.1,terrazzo(),0); box(W/2,D/2-1,H,W+.4,D+2.6,.1,wall,0); box(W/2,D+.1,0,W+.4,.2,H,wall,0); box(W+.1,D/2-1,0,.2,D+2.6,H,wall,0); box(W/2,-2.4,0,W+.4,.2,H,wall,0)
    # a wall of daylight behind a sheer curtain
    for y in (-2.3,-.3,1.7,3.7,D): box(-.06,y,0,.06,.05,H,chrome,0)
    mesh('glass',[(-.06,-2.3,0),(-.06,D,0),(-.06,D,H),(-.06,-2.3,H)],[(0,1,2,3)],pane()); curtain(.22,-2.2,.22,D-.1,.02,H-.05,sheer('#ffffff',.7),40,.05,3,22)
    # the pink arch and a cluster of globe lamps
    n=32; cx,wd,sp=2.0,1.9,1.55; pts=[(cx-wd/2,0),(cx+wd/2,0)]+[(cx+wd/2*math.cos(math.pi*i/n),sp+wd/2*math.sin(math.pi*i/n)) for i in range(n+1)]
    mesh('arch',[(x,D-.006,z) for x,z in pts],[tuple(range(len(pts)))],pinkm)
    for x,y,z,r in ((1.35,4.25,2.2,.17),(1.75,4.55,1.86,.12),(1.02,4.6,1.98,.1)): ball(x,y,z,r,opal); lathe(x,y,z+r,rprof(.004,H-z-r,.0005),chrome,8); bulb((x,y,z-r-.06),14,'#fff1e0',.08)
    # cabinetry along the back wall
    box(5.0,D-.31,0,2.7,.6,.86,lac,.006); box(5.0,D-.31,.86,2.74,.64,.035,top,.006); box(5.0,D-.03,.9,2.74,.02,.5,top,.002)
    for k in range(5): box(3.66+k*.54+.27,D-.615,.06,.006,.006,.76,Mat('gap','#c9ccd1',.5).m,0) if k<4 else None; ball(3.9+k*.54,D-.63,.68,.02,Mat('knob','#8fbff0',.2).m,16)
    lathe(4.3,D-.33,.895,[(0,.0),(.16,.0),(.2,.03),(.21,.09),(.195,.09),(.15,.03),(0,.025)],lac,56); tube([(4.3,D-.08,.9),(4.3,D-.08,1.16),(4.3,D-.16,1.22),(4.3,D-.27,1.2)],.012,chrome)
    box(5.55,D-.3,.895,.42,.36,.3,lac,.03); box(5.55,D-.485,.93,.3,.012,.2,Mat('door','#2a3550',.1).m,.004)      # the steriliser
    box(5.35,D-.15,1.62,1.7,.26,.035,oak,.004)
    for i,x in enumerate((4.7,4.86,5.02)): lathe(x,D-.15,1.655,[(.0,.0),(.035,0),(.04,.09),(.037,.09),(.032,.006),(0,.006)],Mat('cup','#cfe4fb' if i%2 else '#fbd3e3',.25).m,28)
    for i in range(3): soft(5.62,D-.15,1.655+i*.052,.3,.2,.05,fabric('#ffffff',.95,300),.02,.004)
    box(4.15,D-.035,1.5,.66,.03,.4,Mat('bezel','#f4f4f6',.3).m,.01); mesh('screen',[(3.85,D-.052,1.53),(4.45,D-.052,1.53),(4.45,D-.052,1.87),(3.85,D-.052,1.87)],[(0,1,2,3)],glow('#bcd9ff',1.3))
    pot=Mat('pot','#ffffff',.5).m; lathe(.95,D-.55,0,[(.15,0),(.2,.02),(.23,.2),(.215,.4),(.2,.4),(.2,.34),(0,.33)],pot); plant(.95,D-.55,.32,leafmat(),28,1.3,.42,.2,seed=4,spread=.5)
    # the chair, built lying along x with its head at -x, then turned into place
    def chair():
        box(0,0,0,.95,.6,.1,lac,.04); lathe(0,0,.1,rprof(.15,.36,.02),lac,40); box(.1,0,.44,.5,.4,.07,lac,.02); soft(.1,0,.5,.6,.56,.12,uph,.05,.02)
        for (lx,lz,ww,dd,hh,th) in ((-.6,.8,.86,.54,.1,.5),(-1.08,1.13,.26,.3,.085,.5),(.72,.43,.66,.5,.1,.3)):
            o=soft(0,0,0,ww,dd,hh,uph,.045,.015); o.location=(lx,0,lz); o.rotation_euler=(0,th,0)
        for sy in (-1,1): tube([(-.25,sy*.33,.66),(.05,sy*.345,.69),(.35,sy*.33,.63)],.022,chrome)
        lathe(-.35,.62,0,rprof(.09,.95,.02),lac,32); lathe(-.35,.62,.95,[(.0,0),(.12,.0),(.17,.05),(.18,.1),(.165,.1),(.11,.03),(0,.03)],lac,40)
        tube([(-.35,.62,.95),(-.35,.62,1.98),(-.22,.45,2.06),(.12,.14,1.93)],.02,chrome); lathe(.14,.12,1.8,[(0,0),(.13,0),(.155,.03),(.14,.08),(.03,.12),(0,.12)],lac,40); lathe(.14,.12,1.797,[(0,0),(.115,0)],glow('#fff6e6',9),32)
        tube([(.0,-.42,.1),(0,-.6,.7),(.08,-.72,.97)],.025,lac); box(.18,-.8,.97,.44,.3,.05,lac,.02); tube([(.42,-.72,1.0),(.48,-.8,1.0),(.42,-.88,1.0)],.01,chrome)
        for k in range(4): lathe(.04+k*.07,-.9,1.02,rprof(.011,.13,.003),chrome,12)
    place=proto(chair); cxw,cyw,rot=3.35,2.75,-math.pi/2+.38; place(cxw,cyw,0,rot)
    toW=lambda x,y,z:(cxw+x*math.cos(rot)-y*math.sin(rot),cyw+x*math.sin(rot)+y*math.cos(rot),z)
    lp=toW(.14,.12,1.76); area(lp,.2,70,'#fff6e6',toW(-.3,0,.8))
    def stool():
        lathe(0,0,.48,[(0,0),(.18,0),(.2,.03),(.2,.08),(.17,.11),(0,.115)],pinkm,40); lathe(0,0,.05,rprof(.028,.44,.004),chrome,16); lathe(0,0,0,[(0,0),(.26,0),(.26,.02),(.05,.05),(0,.05)],lac,40)
    proto(stool)(4.55,3.6)
    area((-.02,1.5,1.5),5.,1,look=(3,1.5,1.5),portal=True,sy=2.8); area((W/2,1.8,H-.03),3.2,110,'#ffffff',(W/2,1.8,0)); sky(s,40,-112,.12,.4,2.)
    spots={'chair':toW(.1,0,.66),'lamp':toW(.14,.12,1.8),'screen':(4.15,D-.05,1.7),'steriliser':(5.55,D-.45,1.05),'stool':(4.55,3.6,.6),'light':(.3,2.2,1.6)}
    return s,spots
if __name__=='__main__':
    out,w,h,sa,ex=sys.argv[1:6]; s,spots=build(); cam=camera((5.35,-.95,1.4),(2.7,3.3,.95),24); bpy.context.view_layer.update()
    json.dump({k:[round(float(v.x),4),round(1-float(v.y),4)] for k,v in ((k,world_to_camera_view(s,cam,Vector(p))) for k,p in spots.items())},open(out.replace('.png','.json'),'w'))
    render2(out,int(w),int(h),int(sa),float(ex),6000)
