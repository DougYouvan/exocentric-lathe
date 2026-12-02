"""Render a grayscale stereographic trefoil and three synchronized coordinate views."""
from pathlib import Path
from matplotlib.font_manager import FontProperties, findfont
import numpy as np
import math
from PIL import Image, ImageDraw, ImageFont

W,H=1320,800
out=Path(__file__).resolve().parent
bg='white'
txt='#171717'
muted='#414141'
line='#bbbbbb'
axis='#cccccc'
blue='#383838'
gold='#585858'
lilac='#343434'
heading=findfont(FontProperties(family='DejaVu Serif'))
sans=findfont(FontProperties(family='DejaVu Sans'))
bold=findfont(FontProperties(family='DejaVu Sans', weight='bold'))
mono=findfont(FontProperties(family='DejaVu Sans Mono'))
T=2*np.pi

def coords(t):
    return np.stack((np.cos(3*t),np.sin(3*t),np.cos(2*t),np.sin(2*t)),axis=-1)

def stereo(q):
    x,y,z,w=q.T
    return np.column_stack((z,w,y))/(np.sqrt(2)-x[:,None])

def camera(points):
    a,b=np.deg2rad([82,16])
    X,Y,Z=points.T
    u=X*np.cos(a)+Y*np.sin(a)
    v=-X*np.sin(a)+Y*np.cos(a)
    return np.column_stack((u,-v*np.cos(b)-Z*np.sin(b),Z*np.cos(b)-v*np.sin(b)))
    # top image direction is chosen independently of the viewing depth

param=np.linspace(0,T,1440,endpoint=False)
center=stereo(coords(param))
distance=np.hypot(center[:,0],center[:,1])
assert np.max(abs((distance-np.sqrt(2))**2+center[:,2]**2-1))<1e-12
# A thin tube gives the space curve a visible edge and preserves crossing depth.
tan=np.roll(center,-1,axis=0)-np.roll(center,1,axis=0)
tan/=np.linalg.norm(tan,axis=1,keepdims=True)
normal=np.cross(tan,np.array([0.,0.,1.]))
normal/=np.linalg.norm(normal,axis=1,keepdims=True)
binormal=np.cross(tan,normal)
angle=np.linspace(0,T,36,endpoint=False)
rdir=np.cos(angle)[None,:,None]*normal[:,None,:]+np.sin(angle)[None,:,None]*binormal[:,None,:]
mesh=center[:,None,:]+.103*rdir
mesh_cam=camera(mesh.reshape(-1,3)).reshape(mesh.shape)
low=mesh_cam[:,:,:2].min(axis=(0,1))
high=mesh_cam[:,:,:2].max(axis=(0,1))
factor=min(640/(high[0]-low[0]),461/(high[1]-low[1]))
trans=np.array([390,458])-(low+high)*.5*factor
def project3(q):
    return camera(stereo(q))[:,:2]*factor+trans

def colorfield(n):
    return np.full((len(n), 3), .52)

def draw_tube(draw,k):
    pix=mesh_cam[...,:2]*factor+trans
    quad=np.stack((pix,np.roll(pix,-1,axis=0),np.roll(np.roll(pix,-1,axis=0),-1,axis=1),np.roll(pix,-1,axis=1)),axis=2)
    depth=mesh_cam[...,2]
    d=(depth+np.roll(depth,-1,axis=0)+np.roll(depth,-1,axis=1)+np.roll(np.roll(depth,-1,axis=0),-1,axis=1))/4
    rn=camera(rdir.reshape(-1,3)).reshape(rdir.shape)
    rn=(rn+np.roll(rn,-1,axis=1))/2
    light=np.array([-.42,-.56,.72]); light/=np.linalg.norm(light)
    half=light+[0,0,1];half/=np.linalg.norm(half)
    diffuse=np.maximum(0,rn@light)
    spec=np.maximum(0,rn@half)**21
    base=colorfield(param/T)[:,None,:]
    rgb=np.clip(base*(.48+.56*diffuse[:,:,None])+.32*spec[:,:,None],0,1)
    faces=np.rint(k*quad).astype(int).reshape(-1,8).tolist()
    colorset=np.rint(255*rgb).astype(np.uint8).reshape(-1,3).tolist()
    for i in np.argsort(d.ravel()):
        draw.polygon(faces[i],fill=tuple(colorset[i]))

small=[(888,319,84),(1151,319,84)]
mix=(1030,590,117)
def xypos(x,y,plot):
    a,b,r=plot
    return (a+r*x,b-r*y)

def base_drawing(k):
    im=Image.new('RGB',(int(W*k),int(H*k)),bg); d=ImageDraw.Draw(im)
    def write(x,y,s,n,ff=sans,fill=txt,anchor='la'):
        f=ImageFont.truetype(ff,round(k*n))
        d.text((round(x*k),round(y*k)),s,font=f,fill=fill,anchor=anchor)
    def path(pts,c,width):
        d.line([(round(x*k),round(y*k)) for x,y in pts],fill=c,width=max(1,round(width*k)),joint='curve')
    def ring(cx,cy,r,c,width):
        d.ellipse([round((cx-r)*k),round((cy-r)*k),round((cx+r)*k),round((cy+r)*k)],outline=c,width=max(1,round(width*k)))
    def plot_axes(plot,labels):
        x,y,r=plot; end=r*1.09
        path([(x-end,y),(x+end,y)],axis,.85);path([(x,y-end),(x,y+end)],axis,.85)
        write(x+end+6,y-9,labels[0],15,sans,muted)
        write(x+5,y-end-10,labels[1],15,sans,muted)
    write(45,28,'The four-dimensional lathe trace',44,heading)
    write(48,84,'One point follows two circular motions at once. The white markers show the same instant in every view.',22,sans,muted)
    path([(46,125),(1274,125)],line,1);path([(731,151),(731,714)],line,1)
    write(47,146,'The trefoil',34,heading)
    write(49,193,'Stereographic projection into three dimensions',20,sans,muted)
    draw_tube(d,k)
    write(772,154,'Input orbit',24,bold);write(1035,154,'Feed orbit',24,bold)
    write(772,185,'xy plane  ·  3 turns',20,sans,muted);write(1035,185,'zw plane  ·  2 turns',20,sans,muted)
    for plot,c,labels in zip(small,(blue,gold),(('x','y'),('z','w'))):
        cx,cy,r=plot;plot_axes(plot,labels);ring(cx,cy,r,c,3)
    path([(773,427),(1274,427)],line,1)
    write(772,441,'Mixed projection',24,bold)
    write(772,474,'xw plane',19,sans,muted)
    plot_axes(mix,('x','w'))
    ts=np.linspace(0,T,1501)
    path([xypos(x,w,mix) for x,w in zip(np.cos(3*ts),np.sin(2*ts))],lilac,3)
    path([(46,733),(1274,733)],line,1)
    write(48,753,'(x, y, z, w) = (cos 3t, sin 3t, cos 2t, sin 2t)',20,mono,txt)
    write(1010,754,'Equal orbit radii',19,sans,muted)
    return im

def dots(image,k,t):
    q=coords(np.array([t]));x,y,z,w=q[0]
    positions=[project3(q)[0],xypos(x,y,small[0]),xypos(z,w,small[1]),xypos(x,w,mix)]
    d=ImageDraw.Draw(image)
    for idx,(px,py) in enumerate(positions):
        # A dark outline keeps the tracked point legible on pale and dark strokes.
        radius=(8 if idx==0 else 6.3)*k
        p,q=px*k,py*k
        d.ellipse([round(p-radius),round(q-radius),round(p+radius),round(q+radius)],
                  outline='black',width=max(1,round(2*k)),fill='white')
    return image

full=base_drawing(3)
dots(full.copy(),3,math.pi/4).convert('L').save(out/'projections.png',dpi=(300,300),optimize=True)
k=.8
sz=(round(W*k),round(H*k))
background=full.resize(sz,Image.Resampling.LANCZOS)
# Use one fixed palette so the stationary trace doesn't flicker during the loop.
palette=background.quantize(colors=253,method=Image.Quantize.MEDIANCUT)
entries=palette.getpalette()[:253*3]+[255,255,255,0,0,0,255,255,255]
palette.putpalette(entries)
fps=20
frames=[]
for i in range(240):
    rgb=dots(background.copy(),k,2*np.pi*i/240)
    frames.append(rgb.quantize(palette=palette,dither=Image.Dither.NONE))
frames[0].save(out/'trace.gif',save_all=True,append_images=frames[1:],
               duration=1000//fps,loop=0,disposal=1,optimize=True)
