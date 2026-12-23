"""Key art: a glossy porcelain molar floating among soap bubbles, on a transparent background."""
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from lib import *
def molar(mat):
    mb=bpy.data.metaballs.new('molar'); mb.resolution=.03; mb.render_resolution=.03; mb.threshold=.6
    def b(x,y,z,r):
        e=mb.elements.new(); e.co=(x,y,z); e.radius=r; e.stiffness=2.
    for sx in (-1,1):
        b(sx*.3,0,.45,.66)                                   # two crown lobes leave a soft dip between them
        for k in range(8): t=k/7; b(sx*(.25+.1*t),0,-.12-.92*t,.47-.27*t)      # a root that tapers
    b(0,0,.2,.64)
    ob=bpy.data.objects.new('mb',mb); bpy.context.scene.collection.objects.link(ob); bpy.context.view_layer.update()
    me=bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(ob)
    o=link(bpy.data.objects.new('molar',me),mat,True); mod(o,'SMOOTH',factor=.6,iterations=12); mod(o,'SUBSURF',levels=1,render_levels=1); return o
def build(angle=0):
    s=reset(); studio(.42); softbox(); o=molar(porcelain()); o.scale=(.74,.74,.74); o.rotation_euler=(.12,-.2+angle*.3,.35+angle); o.location=(0,0,.08)
    bm=bubble(); R=random.Random(11)
    for x,z,r,y in ((-1.02,.62,.2,.3),(.98,.42,.27,-.5),(-.72,-.78,.13,-.4),(.78,-.72,.17,.5),(-.3,1.02,.1,.2),(.36,.98,.14,-.3),(1.12,-.08,.09,.1),(-1.14,-.12,.1,-.2),(0.05,-1.1,.08,-.6)):
        ball(x,y,z,r,bm)
    return s
if __name__=='__main__':
    out,w,h,sa,ex=sys.argv[1:6]; ang=float(sys.argv[6]) if len(sys.argv)>6 else 0
    build(ang); camera((0,-6.4,.25),(0,0,0),85); render2(out,int(w),int(h),int(sa),float(ex),6500,True)
