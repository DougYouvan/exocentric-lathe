"""Make grayscale print plates from the original public v1.0.0 gallery.

Give the program the extracted Exocentric_Lathe_Gallery directory. Output PNGs
retain the original pixel dimensions. Darker density ink means more hits.
"""
import argparse
from pathlib import Path
import numpy as np
from PIL import Image, ImageOps, ImageDraw, ImageFont
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def convert_plate(src, dst):
    with Image.open(src) as image:
        rgb = image.convert("RGB")
        bg = rgb.getpixel((0,0))
        if src.stem == "notebook_blue":
            gray = ImageOps.invert(rgb.getchannel("B"))
        elif src.stem.startswith("surface"):
            gray = ImageOps.grayscale(rgb)
            mask = np.all(np.asarray(rgb) == bg, axis=-1)
            gray.paste(255, mask=Image.fromarray(mask))
        else:
            raw = ImageOps.grayscale(rgb)
            level = raw.getpixel((0,0))
            gray = raw.point([round(255*(1-max(0,(v-level)/max(1,255-level)))) for v in range(256)])
        gray.save(dst, dpi=(600,600),optimize=True)

def construction(source, dst):
    with np.load(source/"lathe_geometry.npz") as a:
        theta, support = a["theta_rad"], a["support"]
        supports = support[:, None]*np.column_stack((np.cos(theta),np.sin(theta)))
        fig, ax = plt.subplots(figsize=(8,8))
        centers, first, seed = a['blade_centers'],a['first_contacts'],a['seed']
        for pt in centers[::40]:
            ax.plot([seed[1],pt[1]],[seed[0],pt[0]],lw=.4,color=".77")
        for arr, label, ls, gray in [(supports,"Signed support",":",".30"),(centers,"Blade centers","--",".22"),(first,"First contact","-",".05")]:
            closed=np.vstack((arr,arr[0]))
            ax.plot(closed[:,1],closed[:,0],ls=ls,color=gray,lw=1.4,label=label)
        angle=np.deg2rad(67.75)
        rot=np.array([[np.cos(angle),np.sin(angle)],[-np.sin(angle),np.cos(angle)]])
        pts=np.rint(a['template_xy']@rot)
        ax.scatter(pts[:,1],pts[:,0],s=2,marker='.',color=".45",label="Template at 67.75°")
        ax.plot(0,0,"k+",label="Spindle"); ax.plot(seed[1],seed[0],"ko",ms=3,label="Ray origin")
        ax.invert_yaxis(); ax.set_aspect("equal");ax.axis("off");ax.legend(frameon=False,fontsize=9)
        fig.savefig(dst,dpi=600);plt.close(fig)
    with Image.open(dst) as im: gray=im.convert('L')
    gray.save(dst,dpi=(600,600),optimize=True)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("gallery", type=Path);p.add_argument("--out",type=Path,default=Path("plates"))
    args=p.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    for src in sorted(args.gallery.glob("*.png")):
        if src.stem=="cut_construction": construction(args.gallery,args.out/src.name)
        else: convert_plate(src,args.out/src.name)
    with np.load(args.gallery/"lathe_geometry.npz") as a:
        centers=a['blade_centers'][:,::-1]; radius=float(a['radius'])
        lo=centers.min(axis=0)-radius-12; hi=centers.max(axis=0)+radius+12
        circles=[]
        for i in range(0,len(centers),12):
            x,y=centers[i]
            circles.append(f'<circle cx="{x}" cy="{y}" r="{radius}" stroke="#666" stroke-width="0.7"/>')
        x,y=centers[0]
        circles.append(f'<circle cx="{x}" cy="{y}" r="{radius}" stroke="black" stroke-width="2"/>')
        width,height=hi-lo
        svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{lo[0]} {lo[1]} {width} {height}"><title>120 blade circles, one emphasized</title><rect x="{lo[0]}" y="{lo[1]}" width="{width}" height="{height}" fill="white"/><g fill="none">'+''.join(circles)+'</g></svg>'
        (args.out/'blade_lines.svg').write_text(svg)
    thumbs=[('blade_lines','Blade paths'),('blade_density','Path density'),('cut_construction','First contact'),('surface_RLLR','RLLR surface')]
    plate=Image.new('L',(1600,490),255);draw=ImageDraw.Draw(plate)
    from matplotlib.font_manager import findfont
    font=ImageFont.truetype(findfont('DejaVu Sans'),26)
    for i,(name,label) in enumerate(thumbs):
        with Image.open(args.out/(name+'.png')) as im:
            im.thumbnail((395,400),Image.Resampling.LANCZOS)
            plate.paste(im,(i*400+(400-im.width)//2,15+(400-im.height)//2))
        draw.text((i*400+200,437),label,font=font,fill=20,anchor='mt')
    plate.save(args.out/'overview.png',dpi=(300,300))

if __name__=="__main__":
    main()
