import math, os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from pathlib import Path
DOCS=Path(__file__).resolve().parents[1]
OUT=str(DOCS/'models')
IMG=str(DOCS/'renders')
os.makedirs(OUT,exist_ok=True);os.makedirs(IMG,exist_ok=True)

class Mesh:
    def __init__(self,name,color):
        self.name=name;self.color=color;self.verts=[];self.faces=[]
    def add(self,v,f):
        n=len(self.verts);self.verts.extend(v);self.faces.extend([[x+n for x in ff] for ff in f])

def box(name,center,dims,color):
    cx,cy,cz=center;dx,dy,dz=[a/2 for a in dims]
    v=[(cx-dx,cy-dy,cz-dz),(cx+dx,cy-dy,cz-dz),(cx+dx,cy+dy,cz-dz),(cx-dx,cy+dy,cz-dz),
       (cx-dx,cy-dy,cz+dz),(cx+dx,cy-dy,cz+dz),(cx+dx,cy+dy,cz+dz),(cx-dx,cy+dy,cz+dz)]
    f=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(4,7,3,0)]
    m=Mesh(name,color);m.add(v,f);return m

def cyl(name,center,r,h,color,seg=64):
    cx,cy,cz=center;v=[];f=[]
    for z in [cz-h/2,cz+h/2]:
        for i in range(seg):
            a=2*math.pi*i/seg;v.append((cx+r*math.cos(a),cy+r*math.sin(a),z))
    # Keep caps as single n-gons so renders do not show triangular fan artifacts.
    f.append(tuple(reversed(range(seg))))
    f.append(tuple(seg+i for i in range(seg)))
    for i in range(seg):
        j=(i+1)%seg
        f.append((i,j,seg+j,seg+i))
    m=Mesh(name,color);m.add(v,f);return m

def rotated_box(name,center,dims,angle,color):
    cx,cy,cz=center;dx,dy,dz=[a/2 for a in dims]
    ca,sa=math.cos(angle),math.sin(angle)
    base=[(-dx,-dy,-dz),(dx,-dy,-dz),(dx,dy,-dz),(-dx,dy,-dz),
          (-dx,-dy,dz),(dx,-dy,dz),(dx,dy,dz),(-dx,dy,dz)]
    v=[]
    for x,y,z in base:
        v.append((cx+x*ca-y*sa,cy+x*sa+y*ca,cz+z))
    f=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(4,7,3,0)]
    m=Mesh(name,color);m.add(v,f);return m

def torus(name,center,R,r,color,seg=72,minor=12):
    cx,cy,cz=center;v=[];f=[]
    for i in range(seg):
        a=2*math.pi*i/seg
        for j in range(minor):
            b=2*math.pi*j/minor
            rr=R+r*math.cos(b)
            v.append((cx+rr*math.cos(a),cy+rr*math.sin(a),cz+r*math.sin(b)))
    for i in range(seg):
        ni=(i+1)%seg
        for j in range(minor):
            nj=(j+1)%minor
            f.append((i*minor+j,ni*minor+j,ni*minor+nj,i*minor+nj))
    m=Mesh(name,color);m.add(v,f);return m

def strip(name,points,width,color):
    # Continuous flat ribbon. Perpendiculars are computed at each centerline point,
    # so adjoining segments share edges instead of splitting at bends.
    v=[];f=[]
    half=width/2
    perps=[]
    for i,p in enumerate(points):
        if i==0:
            dx=points[1][0]-p[0];dy=points[1][1]-p[1]
        elif i==len(points)-1:
            dx=p[0]-points[i-1][0];dy=p[1]-points[i-1][1]
        else:
            dx=points[i+1][0]-points[i-1][0];dy=points[i+1][1]-points[i-1][1]
        ln=(dx*dx+dy*dy)**0.5 or 1
        perps.append((-dy/ln*half,dx/ln*half))
    for (x,y,z),(px,py) in zip(points,perps):
        # top-left, top-right, bottom-right, bottom-left
        v.extend([(x+px,y+py,z+0.08),(x-px,y-py,z+0.08),(x-px,y-py,z-0.08),(x+px,y+py,z-0.08)])
    for i in range(len(points)-1):
        a=4*i;b=4*(i+1)
        f.extend([
            (a,a+1,b+1,b),
            (a+3,b+3,b+2,a+2),
            (a,b,b+3,a+3),
            (a+1,a+2,b+2,b+1),
        ])
    f.append((0,3,2,1))
    e=4*(len(points)-1)
    f.append((e,e+1,e+2,e+3))
    m=Mesh(name,color);m.add(v,f);return m

def make_meshes(exploded=True):
    zsep=8.5 if exploded else 3.6
    ms=[]
    # Skin/contact layer: a thin circular acoustic board, deliberately dominant in diameter.
    ms.append(cyl('sensor_board',(0,0,0),24,1.1,'#17533f',72))
    ms.append(cyl('sensor_skin_surface',(0,0,-0.62),23.2,0.18,'#1d654d',72))
    # Small central acoustic recess and port; no black crater or rubber tire.
    ms.append(cyl('mic_recess',(0,0,-0.76),3.25,0.16,'#0c1110',48))
    ms.append(torus('mic_copper_ring',(0,0,-0.82),3.9,0.22,'#caa037',48,8))
    # Flush perimeter contact pads.
    for i in range(8):
        a=2*math.pi*i/8
        x,y=19.4*math.cos(a),19.4*math.sin(a)
        pad=rotated_box('contact_%02d'%i,(x,y,-0.82),(4.0,1.25,0.18),a+math.pi/2,'#d3aa3d')
        ms.append(pad)
    # Thin compliant rim seal.
    ms.append(torus('rubber_rim',(0,0,-0.95),22.7,0.55,'#202322',72,10))

    # Battery/thermal sandwich candidate: peripheral pouch cell, insulating spacer,
    # and thin metal heat-spreading covers. The center remains open for the acoustic cavity.
    if exploded:
        z_ins,z_metal_lo,z_batt,z_metal_hi=1.15,2.05,3.10,4.15
    else:
        z_ins,z_metal_lo,z_batt,z_metal_hi=0.82,1.08,1.52,1.98
    bx,by=10.5,0.0
    ms.append(box('thermal_insulator',(bx,by,z_ins),(12.5,23.0,0.30),'#242827'))
    ms.append(box('metal_heatspreader_bottom',(bx,by,z_metal_lo),(11.0,22.0,0.28),'#c9ced1'))
    ms.append(box('battery_pouch',(bx,by,z_batt),(9.0,20.0,1.05),'#243342'))
    ms.append(box('battery_terminal_tab',(bx-5.0,by+6.0,z_batt+0.15),(2.0,3.0,0.22),'#caa037'))
    ms.append(box('metal_heatspreader_top',(bx,by,z_metal_hi),(11.0,22.0,0.28),'#d7dbdd'))

    # Compute/display layer: also circular, so the product reads as a puck stack rather than a growth on a slab.
    ms.append(cyl('main_board',(0,0,zsep),20,1.1,'#17533f',64))
    # Display is centered and user-facing.
    ms.append(box('display_module',(0,2,zsep+1.35),(18,18,1.0),'#111820'))
    ms.append(box('display_glass',(0,2,zsep+1.9),(16.4,16.4,0.18),'#203d59'))
    # RF shield and antenna zone sit behind/near the edge in the concept model.
    ms.append(box('esp32_rf_shield',(-7,-9,zsep+1.15),(14,10,2.0),'#c9cdcf'))
    ms.append(box('esp32_antenna',(-7,-13.5,zsep+2.20),(12,2.4,0.18),'#2f3436'))
    # Low-profile edge connectors, deliberately not oversized.
    ms.append(box('usb_c',(-20.1,-5,zsep+0.9),(2.6,6.8,2.0),'#d9dcdd'))
    ms.append(box('microsd',(9,18.9,zsep+0.8),(9,2.2,1.5),'#d9dcdd'))
    # Noise-reference microphone candidate near the outward-facing display edge.
    ms.append(box('noise_mic',(15,-7,zsep+0.95),(3.0,2.2,0.7),'#d3aa3d'))

    # Light enclosure massing rings. These are conceptual mechanical context, not final enclosure CAD.
    ms.append(torus('enclosure_lower_ring',(0,0,-1.45),24.15,0.38,'#dedbd4',72,10))
    ms.append(torus('enclosure_upper_ring',(0,0,zsep+2.45),21.05,0.34,'#dedbd4',72,10))

    # Short internal flex ribbon: visible as a deliberate engineered interconnect, not a growth.
    flex_pts=[]
    for i in range(17):
        t=i/16
        x=-14+16*t
        y=16+5*math.sin(math.pi*t)
        z=0.2+(zsep-0.4)*(t*t*(3-2*t))
        flex_pts.append((x,y,z))
    ms.append(strip('flex_connector',flex_pts,3.6,'#c9872e'))
    return ms

def write_obj(meshes,path):
    with open(path,'w') as f:
        f.write('# Asculto conceptual two-board ergonomic puck massing model\n')
        ofs=1
        for m in meshes:
            f.write('o '+m.name+'\n')
            for v in m.verts:f.write('v %.4f %.4f %.4f\n'%v)
            for fa in m.faces:f.write('f '+' '.join(str(x+ofs) for x in fa)+'\n')
            ofs += len(m.verts)

def render(meshes,path,title,exploded=True):
    fig=plt.figure(figsize=(10,7),dpi=180)
    ax=fig.add_subplot(111,projection='3d')
    for m in meshes:
        polys=[[m.verts[i] for i in fa] for fa in m.faces]
        pc=Poly3DCollection(polys,facecolors=m.color,edgecolor=(0,0,0,0.08),linewidths=0.08,shade=True,alpha=0.98)
        ax.add_collection3d(pc)
    ax.set_xlim(-29,29);ax.set_ylim(-27,27);ax.set_zlim(-4,17 if exploded else 10)
    ax.set_box_aspect((58,54,21 if exploded else 14))
    ax.view_init(elev=25,azim=-55)
    ax.set_axis_off();fig.patch.set_facecolor('white')
    ax.text2D(0.03,0.96,title,transform=ax.transAxes,fontsize=13,weight='bold',color='#17202a')
    ax.text2D(0.03,0.92,'Conceptual ergonomic massing model, not fabrication geometry',transform=ax.transAxes,fontsize=8,color='#4a5560')
    plt.tight_layout(pad=0)
    fig.savefig(path,bbox_inches='tight',pad_inches=0.05)
    plt.close(fig)

meshes=make_meshes(True)
write_obj(meshes,OUT+'/asculto-twoboard-concept.obj')
print(OUT+'/asculto-twoboard-concept.obj')
