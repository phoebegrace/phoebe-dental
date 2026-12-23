"""The teeth model for the smile studio: crowded or aligned, natural or whitened, with or without a clear aligner."""
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from lib import *
S=.02                                                    # scene units per millimetre
KIND=['inc','inc','can','pm','pm','mol','mol']
UP=dict(a=28,b=45,w=[8.6,6.6,7.6,7.0,6.8,10.2,9.6],d=[7.0,6.2,8.0,9.0,9.0,11.0,10.8],h=[10.8,9.5,10.5,8.2,7.6,7.2,6.8])
LO=dict(a=26,b=41.5,w=[5.4,5.9,6.9,7.0,7.2,11.0,10.4],d=[6.0,6.3,7.5,8.0,8.3,10.3,10.0],h=[9.2,9.5,10.6,8.4,7.8,7.4,6.8])
# how far each tooth is out of line when crowded: (turn in degrees, push outward in mm, lift in mm), midline outward
CROWD={('up',1):[(14,.6,0),(-18,-1.9,.3),(16,1.7,-1.1),(6,.3,0),(-4,0,0),(0,0,0),(0,0,0)],('up',-1):[(-9,-.5,.2),(22,-1.7,0),(-13,1.9,-1.2),(-5,.2,0),(3,0,0),(0,0,0),(0,0,0)],
       ('lo',1):[(-16,-1.,0),(20,1.1,.4),(-10,-.6,0),(4,0,0),(0,0,0),(0,0,0),(0,0,0)],('lo',-1):[(18,.9,.3),(-22,-1.4,0),(12,1.2,-.5),(-3,0,0),(0,0,0),(0,0,0),(0,0,0)]}
def curve(a,b,n=600):
    f=[(-1+2*i/n)*math.pi/2*.975 for i in range(n+1)]; P=[(a*math.sin(q),-b*math.cos(q)) for q in f]; L=[0]
    for i in range(n): L.append(L[-1]+math.dist(P[i],P[i+1]))
    mid=L[n//2]
    def at(s):                                           # s: millimetres along the arch from the midline
        t=s+mid; i=max(0,min(n-1,next((k for k in range(n) if L[k+1]>=t),n-1))); u=(t-L[i])/max(1e-9,L[i+1]-L[i])
        p=(P[i][0]+(P[i+1][0]-P[i][0])*u,P[i][1]+(P[i+1][1]-P[i][1])*u); tx,ty=P[i+1][0]-P[i][0],P[i+1][1]-P[i][1]; l=math.hypot(tx,ty); return p,(tx/l,ty/l),(ty/l,-tx/l)
    return at
def rings(kind,w,d,hc,grow=0,from_z=-4.):
    g=grow
    if kind=='inc': R=[(from_z,.30*w,.36*d,2.2),(0,.42*w,.46*d,2.3),(.45*hc,.5*w,.5*d,2.6),(.82*hc,.5*w,.30*d,3.),(.97*hc,.47*w,.13*d,3.2),(hc,.40*w,.05*d,2.5)]
    elif kind=='can': R=[(from_z,.32*w,.38*d,2.2),(0,.42*w,.47*d,2.3),(.42*hc,.5*w,.5*d,2.4),(.72*hc,.44*w,.36*d,2.4),(.92*hc,.22*w,.2*d,2.2),(hc,.07*w,.07*d,2.)]
    else: R=[(from_z,.36*w,.38*d,2.4),(0,.44*w,.45*d,2.8),(.4*hc,.5*w,.5*d,3.2),(.8*hc,.49*w,.49*d,3.4),(.97*hc,.40*w,.40*d,3.),(.88*hc,.15*w,.15*d,2.4)]
    return [(z+(g if z>0 else 0),a+g,b+g,e) for z,a,b,e in R]
def tooth_mesh(kind,w,d,hc,frame,sign,z0,turn=0,push=0,lift=0,grow=0,from_z=-4.,seg=28):
    (px,py),t,n=frame; c,s_=math.cos(math.radians(turn)),math.sin(math.radians(turn)); V=[];F=[]; R=rings(kind,w,d,hc,grow,from_z)
    def world(x,y,z):
        x,y=x*c-y*s_,x*s_+y*c; y+=push; return ((px+t[0]*x+n[0]*y)*S,(py+t[1]*x+n[1]*y)*S,(z0+sign*(z+lift))*S)
    for k,(z,a,b,e) in enumerate(R):
        for i in range(seg):
            q=i/seg*math.tau; cq,sq=math.cos(q),math.sin(q); zz=z
            if k==4 and kind=='pm': zz+=.09*hc*(max(0,sq)**2+.75*max(0,-sq)**2)
            if k==4 and kind=='mol': zz+=.1*hc*abs(math.sin(2*q))**1.4
            V.append(world(a*abs(cq)**(2/e)*(1 if cq>=0 else -1),b*abs(sq)**(2/e)*(1 if sq>=0 else -1),zz))
    for k in range(len(R)-1):
        for i in range(seg): F.append((k*seg+i,k*seg+(i+1)%seg,(k+1)*seg+(i+1)%seg,(k+1)*seg+i))
    top=len(V); V.append(world(0,0,R[-1][0]-(.02*hc if kind in('pm','mol') else -.01*hc))); bot=len(V); V.append(world(0,0,R[0][0]))
    for i in range(seg): F.append(((len(R)-1)*seg+i,(len(R)-1)*seg+(i+1)%seg,top)); F.append((bot,(i+1)%seg,i))
    if sign<0: F=[tuple(reversed(f)) for f in F]
    return V,F
def join(parts,mat,sub=2):
    V=[];F=[]
    for v,f in parts: b=len(V); V+=v; F+=[tuple(i+b for i in q) for q in f]
    o=mesh('part',V,F,mat,True); mod(o,'SUBSURF',levels=1,render_levels=sub); return o
def arch(A,name,sign,z0,scale,enamel,gum,crowded,aligner=None):
    at=curve(A['a']*scale,A['b']*scale); teeth=[]; shells=[]; spans=[]
    for side in (1,-1):
        s=0
        for j in range(7):
            w=A['w'][j]*scale; c=side*(s+w/2); s+=w; fr=at(c); tr=CROWD[(name,side)][j] if crowded else (0,0,0)
            teeth.append(tooth_mesh(KIND[j],w*.985,A['d'][j],A['h'][j],fr,sign,z0,tr[0]*side if False else tr[0],tr[1],tr[2])); spans.append((c,w,A['d'][j]))
            if aligner: shells.append(tooth_mesh(KIND[j],w*.985,A['d'][j],A['h'][j],fr,sign,z0,0,0,0,grow=.42,from_z=1.2))
    join(teeth,enamel)
    if aligner: join(shells,aligner)
    # the gum: a ridge swept along the arch, rising into a point between neighbouring teeth
    Lh=sum(A['w'])*scale+2.5; M=168; V=[];F=[]; inner=[]
    for i in range(M+1):
        s=-Lh+2*Lh*i/M; (px,py),t,n=at(max(-Lh+.01,min(Lh-.01,s))); c,w,d=min(spans,key=lambda q:abs(q[0]-s)); u=min(1,abs(s-c)/(w/2)); P=u**2.4; hd=.46*d*(1-.25*P); zm=.2+2.7*P; zb=-14.
        prof=[(-(hd+3.),zb),(-(hd+2.7),-7.),(-(hd+1.),zm-1.5),(-hd*.5,zm),(hd*.5,zm),(hd+1.,zm-1.5),(hd+2.7,-7.),(hd+3.,zb)]
        for y,z in prof: V.append(((px+n[0]*y)*S,(py+n[1]*y)*S,(z0+sign*z)*S))
        inner.append(((px-n[0]*(hd+2.8))*S,(py-n[1]*(hd+2.8))*S,(z0+sign*(-9.))*S))
    for i in range(M):
        for k in range(8): F.append((i*8+k,i*8+(k+1)%8,(i+1)*8+(k+1)%8,(i+1)*8+k))
    F+=[tuple(range(8)),tuple(reversed(range(M*8,M*8+8)))]
    if sign>0: F=[tuple(reversed(f)) for f in F]
    o=mesh('gum',V,F,gum,True); mod(o,'SUBSURF',levels=1,render_levels=2)
    cx=sum(p[0] for p in inner)/len(inner); cy=sum(p[1] for p in inner)/len(inner); k=len(inner); mesh('plate',inner+[(cx,cy,inner[0][2])],[(i,i+1,k) for i in range(k-1)]+[(k-1,0,k)],gum,True)
def build(crowded=False,white=False,aligner=False):
    s=reset(); studio(.5); softbox()
    en=Mat('enamel','#f7f5ef' if white else '#e4d2ad',.1); en.set('Coat Weight',.7); en.set('Coat Roughness',.04); en.set('Subsurface Weight',.4); en.set('Subsurface Radius',(1,.8,.6)); en.set('Subsurface Scale',.025)
    gm=Mat('gum','#f29db3',.3); gm.set('Coat Weight',.5); gm.set('Subsurface Weight',.45); gm.set('Subsurface Radius',(1,.35,.3)); gm.set('Subsurface Scale',.04)
    al=None
    if aligner:                                           # thin clear plastic: see-through, with a glossy skin
        m=Mat('aligner'); t=m.node('BsdfTransparent'); t.inputs[0].default_value=hexc('#f6faff'); g=m.node('BsdfGlossy'); g.inputs['Roughness'].default_value=.03
        lw=m.node('LayerWeight'); lw.inputs['Blend'].default_value=.45; fac=m.ramp(lw.outputs['Facing'],[(0.,.025),(.55,.1),(1.,.75)])
        x=m.node('MixShader'); m.link(fac,x.inputs[0]); m.link(t.outputs[0],x.inputs[1]); m.link(g.outputs[0],x.inputs[2]); m.link(x.outputs[0],m.out.inputs[0]); al=m.m
    arch(LO,'lo',1,0,1.,en.m,gm.m,crowded); arch(UP,'up',-1,24.5,1.,en.m,gm.m,crowded,al)
    fl=Mat('floor','#ffffff',.5).m; o=mesh('floor',[(-40,-40,-.285),(40,-40,-.285),(40,40,-.285),(-40,40,-.285)],[(0,1,2,3)],fl); o.is_shadow_catcher=True      # keeps only the soft shadow
    return s
if __name__=='__main__':
    out,w,h,sa,ex=sys.argv[1:6]; flags=sys.argv[6] if len(sys.argv)>6 else ''
    build('c' in flags,'w' in flags,'a' in flags); camera((.0,-5.0,.72),(0,-.42,.235),68,11,4.4); render2(out,int(w),int(h),int(sa),float(ex),6200,True)
