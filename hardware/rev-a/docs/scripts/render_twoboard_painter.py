import math, os
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
DOCS=Path(__file__).resolve().parents[1]
model_path=DOCS/'scripts'/'make_twoboard_model.py'
ns={'__file__':str(model_path)}
exec(open(model_path).read(),ns)
IMG=str(DOCS/'renders')
os.makedirs(IMG,exist_ok=True)

def shade(hexcol, factor):
    hexcol=hexcol.lstrip('#');rgb=[int(hexcol[i:i+2],16) for i in (0,2,4)]
    return tuple(max(0,min(255,int(c*factor))) for c in rgb)

def face_data(mesh):
    out=[]
    for fa in mesh.faces:
        pts=[mesh.verts[i] for i in fa]
        proj=[];depth=[]
        for x,y,z in pts:
            u=(x-y)*0.8660254
            v=(x+y)*0.5-z
            proj.append((u,v));depth.append(x+y+1.25*z)
        p0,p1,p2=pts[0],pts[1],pts[2]
        ux,uy,uz=[p1[i]-p0[i] for i in range(3)]
        vx,vy,vz=[p2[i]-p0[i] for i in range(3)]
        nx,ny,nz=(uy*vz-uz*vy,uz*vx-ux*vz,ux*vy-uy*vx)
        nl=(nx*nx+ny*ny+nz*nz)**0.5 or 1
        lx,ly,lz=(-0.35,-0.55,0.76)
        nd=abs((nx*lx+ny*ly+nz*lz)/nl)
        factor=0.64+0.36*nd
        out.append((sum(depth)/len(depth),proj,shade(mesh.color,factor),mesh.name))
    return out

def font(size,bold=False):
    candidates=[
        '/usr/share/fonts/truetype/inter/Inter-%s.ttf'%('Bold' if bold else 'Regular'),
        '/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if bold else ''),
    ]
    for q in candidates:
        if os.path.exists(q):return ImageFont.truetype(q,size)
    return ImageFont.load_default()

def draw_scene(meshes,path,title,subtitle,width=1200,height=760,notes=None,skin_features_last=False):
    faces=[]
    for m in meshes:faces.extend(face_data(m))
    def draw_priority(item):
        name=item[3]
        if skin_features_last and name.startswith(('contact','mic_recess','mic_copper','rubber')):
            return 1
        return 0
    faces.sort(key=lambda x:(draw_priority(x),x[0]))
    us=[];vs=[]
    for _,p,_,_ in faces:
        us.extend([q[0] for q in p]);vs.extend([q[1] for q in p])
    minu,maxu,minv,maxv=min(us),max(us),min(vs),max(vs)
    scale=min((width-150)/(maxu-minu+1),(height-165)/(maxv-minv+1))
    cx=(minu+maxu)/2;cy=(minv+maxv)/2
    SS=2
    im=Image.new('RGB',(width*SS,height*SS),(255,255,255));d=ImageDraw.Draw(im)
    def xy(pt):
        u,v=pt
        return ((width*SS/2)+(u-cx)*scale*SS,(height*SS/2)+24*SS+(v-cy)*scale*SS)
    for _,p,col,name in faces:
        d.polygon([xy(q) for q in p],fill=col)
    im=im.resize((width,height),Image.Resampling.LANCZOS)
    d=ImageDraw.Draw(im)
    d.text((40,24),title,fill=(0,0,0),font=font(24,True))
    d.text((40,56),subtitle,fill=(102,102,102),font=font(14))
    if notes:
        y=height-24*len(notes)-18
        for n in notes:
            d.text((40,y),n,fill=(102,102,102),font=font(13));y+=24
    im.save(path)

def clone_shift(ms,dx,dy,dz,flipz=False):
    out=[]
    for m in ms:
        n=type(m)(m.name,m.color)
        if flipz:n.verts=[(x+dx,y+dy,-z+dz) for x,y,z in m.verts]
        else:n.verts=[(x+dx,y+dy,z+dz) for x,y,z in m.verts]
        n.faces=[list(f) for f in m.faces];out.append(n)
    return out

def groups(meshes):
    sensor=[m for m in meshes if m.name.startswith(('sensor','mic_recess','mic_copper','contact','rubber'))]
    main=[m for m in meshes if m.name.startswith(('main','esp32','usb','microsd','display','noise'))]
    shell=[m for m in meshes if m.name.startswith('enclosure')]
    flex=[m for m in meshes if m.name.startswith('flex')]
    thermal=[m for m in meshes if m.name.startswith(('battery','metal_heatspreader','thermal_insulator'))]
    return sensor,main,shell,flex,thermal

def save_jpg(src,dst,quality=88):
    im=Image.open(src).convert('RGB');im.save(dst,quality=quality,optimize=True)

allmeshes=ns['make_meshes'](True)
sensor,main,shell,flex,thermal=groups(allmeshes)
# Skin-facing detail: flip the sensor board so the contact/acoustic face is visible.
sensor_skin=clone_shift(sensor,0,0,0,flipz=True)
draw_scene(sensor_skin,IMG+'/asculto-contact-board-detail.png','Skin-contact sensor board','Thin circular acoustic board with flush perimeter contacts, small central recessed port, and a narrow compliant rim seal.',notes=['Concept massing only: contact shapes, acoustic recess, and rim are not final fabrication geometry.'],skin_features_last=True)
draw_scene(main,IMG+'/asculto-main-board-detail.png','Main compute and display board','Circular compute board centered on the display, with edge connector access and a deliberate outward-facing noise-reference microphone candidate.',notes=['Concept massing only: connector and display placement are mechanical placeholders, not final PCB layout.'])
draw_scene(thermal,IMG+'/asculto-battery-stack-detail.png','Battery and thermal sandwich candidate','Peripheral pouch-cell pocket with insulating spacer and thin metal heat-spreading covers, offset so the central acoustic cavity and top-edge flex route remain clear.',notes=['Concept massing only: cell size, metal thickness, cutouts, insulation, and thermal path are unresolved engineering decisions.'])
# Separated view: explicit physical separation and a short engineered flex bridge.
sens2=clone_shift(sensor_skin,-30,0,0)
main2=clone_shift(main,29,0,0)
bridge_pts=[]
for i in range(25):
    t=i/24
    x=-5.2+15.4*t
    y=2*math.sin(math.pi*t)
    z=0.88+7.15*(t*t*(3-2*t))
    bridge_pts.append((x,y,z))
connector=ns['strip']('flex_bridge',bridge_pts,3.6,'#c9872e')
draw_scene(sens2+main2+[connector],IMG+'/asculto-twoboard-separated.png','Two-board architecture shown separately','Left: skin-contact acoustic board. Right: circular compute/display board. The orange bridge is the intended short flex interconnect.',width=1400,height=820,notes=['The split is a layered puck architecture, not a circular board growing out of a rectangular slab.'],skin_features_last=True)
# Exploded coaxial product stack.
draw_scene([m for m in allmeshes if not m.name.startswith('flex')],IMG+'/asculto-twoboard-exploded-clean.png','Two-board exploded ergonomic puck stack','Coaxial layers expose the skin-contact acoustic surface, peripheral battery/thermal sandwich, circular compute/display board, and enclosure massing rings.',width=1200,height=800,notes=['The interconnect remains unresolved: short flex ribbon is the current product-like candidate.'])
# Assembled compact stack.
assembled=ns['make_meshes'](False)
draw_scene([m for m in assembled if not m.name.startswith(('flex','battery','metal_heatspreader','thermal_insulator'))],IMG+'/asculto-twoboard-assembled.png','Two-board assembled puck concept','The final product direction should read as one coherent handheld puck, with the board split, battery, thermal spacer, and heat-spreading covers hidden inside the enclosure.',width=1100,height=760,notes=['Concept model only; no enclosure, acoustic, interconnect, or mechanical release is implied.'])

# Compose a clean architecture comparison using the real routed board render and the revised exploded concept.
iso_path=str(DOCS.parent/'fabrication'/'renders'/'Asculto-iso.png')
exploded_path=IMG+'/asculto-twoboard-exploded-clean.png'
if os.path.exists(iso_path):
    W,H=1400,760
    out=Image.new('RGB',(W,H),'white');d=ImageDraw.Draw(out)
    d.text((40,26),'Asculto hardware architecture comparison',fill='black',font=font(24,True))
    labels=['Routed one-board development PCB','Revised two-board ergonomic puck concept']
    board=Image.open(iso_path).convert('RGB')
    board=board.crop((40,80,board.width-40,board.height-30))
    puck=Image.open(exploded_path).convert('RGB')
    puck=puck.crop((80,90,puck.width-60,puck.height-50))
    imgs=[board,puck]
    boxw,boxh=640,600
    for i,(lab,im) in enumerate(zip(labels,imgs)):
        x=40+i*(boxw+24);y=92
        d.text((x,y-26),lab,fill=(0,0,0),font=font(15))
        im.thumbnail((boxw,boxh),Image.Resampling.LANCZOS)
        px=x+(boxw-im.width)//2;py=y+(boxh-im.height)//2
        d.rectangle((x,y,x+boxw,y+boxh),outline=(225,225,225),width=1)
        out.paste(im,(px,py))
    d.text((40,716),'The split concept is a coaxial puck stack with an internal flex interconnect, not an appendage on the development PCB.',fill=(102,102,102),font=font(14))
    out.save(IMG+'/asculto-architecture-comparison.png')

print('rendered revised two-board puck concept')
