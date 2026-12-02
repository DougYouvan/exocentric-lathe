from pathlib import Path
from io import BytesIO
import os
import numpy as np
import matplotlib as mpl
from matplotlib import mathtext
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph, Table, TableStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

base=Path(__file__).resolve().parent
out=base/'research-note.pdf'
from matplotlib import font_manager
fontdir=Path(font_manager.findfont('DejaVu Serif')).parent
for name,fn in [('Body','DejaVuSerif.ttf'),('BodyB','DejaVuSerif-Bold.ttf'),('UI','DejaVuSans.ttf'),('UIB','DejaVuSans-Bold.ttf')]:
    pdfmetrics.registerFont(TTFont(name,str(fontdir/fn)))
pdfmetrics.registerFontFamily('Body',normal='Body',bold='BodyB')
c=canvas.Canvas(str(out),pagesize=(612,792),pageCompression=1)
c.setTitle('Helical Wood and the Geometry of Phase Slip')
c.setAuthor('A research note developed in conversation with Douglas C. Youvan')
ink='#202020'; sub='#555555'; accent='#333333'; clay='#494949'; line='#CCCCCC'
mpl.rcParams.update({'mathtext.fontset':'stix','font.family':'STIXGeneral'})
x=53; w=506; y=0; page=0
def col(v):return HexColor(v)
def txt(v,yy,font,size,color=ink,xx=x):
    c.setFillColor(col(color)); c.setFont(font,size); c.drawString(xx,yy,v)
def pg(title, subtitle=None):
    global page,y
    page+=1
    txt('HELICAL WOOD',750,'UIB',8,accent)
    c.setStrokeColor(col(line));c.line(x,737,x+w,737)
    size=min(21.1,21.1*w/pdfmetrics.stringWidth(title,'BodyB',21.1))
    txt(title,701,'BodyB',size)
    y=680
    if subtitle: p(subtitle,style='intro',after=16)
def p(t,style='body',after=9):
    global y
    config={'body':('Body',10,15.4,ink),'intro':('UI',10.6,16,sub),'caption':('UI',8.7,12.7,sub),'small':('UI',8.7,12.3,sub),'ref':('UI',8.4,11.5,sub)}
    fn,fs,ld,clr=config[style]
    a=Paragraph(t,ParagraphStyle('p',fontName=fn,fontSize=fs,leading=ld,textColor=col(clr)))
    _,h=a.wrap(w,700); y-=h; a.drawOn(c,x,y);y-=after
def heading(t):
    global y
    y-=5;txt(t,y-12,'UIB',12.2,accent);y-=23
def equation(tex,fs=17,after=11):
    global y
    b=BytesIO()
    mathtext.math_to_image('$'+tex+'$', b, prop=mpl.font_manager.FontProperties(size=fs),format='png', dpi=320,color=ink)
    b.seek(0);img=Image.open(b); iw,ih=img.size
    dw,dh=iw*72/320,ih*72/320
    scale=min(1,(w-8)/dw);dw*=scale;dh*=scale
    y-=dh+4;c.drawImage(ImageReader(img),x+(w-dw)/2,y,width=dw,height=dh,mask='auto');y-=after
def plate(filename,height):
    global y
    im=Image.open(base/filename); iw,ih=im.size
    width=min(w,height*iw/ih);h=width*ih/iw
    y-=h;c.drawImage(ImageReader(im),x+(w-width)/2,y,width=width,height=h);y-=5
def table(rows,widths):
    global y
    t=Table(rows,colWidths=widths,hAlign='LEFT')
    t.setStyle(TableStyle([('FONTNAME',(0,0),(-1,0),'UIB'),('FONTNAME',(0,1),(-1,-1),'UI'),('FONTSIZE',(0,0),(-1,-1),9.2),('TEXTCOLOR',(0,0),(-1,-1),col(ink)),('BACKGROUND',(0,0),(-1,0),col('#E5E5E5')),('LINEBELOW',(0,-1),(-1,-1),.7,col(line)),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]))
    _,h=t.wrap(w,500); y-=h;t.drawOn(c,x,y);y-=11
def end():
    print('page',page,'bottom of text',round(y))
    if y<52:raise ValueError('Page content overflows')
    c.setStrokeColor(col(line));c.line(x,43,x+w,43)
    txt('Douglas C. Youvan’s exocentric lathe',27,'UI',8,sub)
    c.setFillColor(col(sub));c.setFont('UI',8);c.drawRightString(x+w,27,str(page))
    c.showPage()
def link(label,url):return f'<a href="{url}" color="#333333"><u>{label}</u></a>'

pg('Helical Wood and the Geometry of Phase Slip','A research note developed in conversation with Douglas C. Youvan · 2 December 2026')
p('Douglas C. Youvan traces the origin of <i>Helical Wood</i> to making stagecoach parts on a homemade duplicating lathe. A tracer followed a template on one side, and a blade cut on the other. He introduced a controlled phase slip in the transmission and placed the template off the rotational axis. As the tool advanced along the stock, each successive slice recorded a different angular phase.')
p('That history suggests an inverse question. Given the finished sculpture and its spindle axis, how much of the transmission’s motion can we read back from the wood?')
heading('From the mechanism to an equation')
p('Let K be the filled planar cross-section left by the cutter at a reference phase. Cutter size and the tracing geometry can change the template into a different profile. In the archived Squashed Diamond calculation, first contact with the blade paths determines K’s sampled outline [1]. We take that effective section as the input to the axial sweep.')
equation(r'K_s=e^{i\phi(s)}K,\qquad {\cal S}=\{(e^{i\phi(s)}p,s):p\in K,\ 0\leq s\leq H\}.',16)
p('The complex number p records a point relative to the spindle. The coordinate s is axial distance, and the unwrapped angle φ(s) records the transmission phase relative to the starting slice. Constant slip per unit feed means φ(s) = κs. A marked point at radius a then travels on a helix of radius a and pitch 2π/|κ|.')
plate('Helical_Wood_Sweep.png',166)
p('Two slices of an off-axis circular section, drawn dashed and solid, and the corresponding one-turn solid. The guide rings mark parallel cross-sections. This is a mathematical reconstruction of the mechanism’s action on a disk.',style='caption',after=10)
p('We derive a lower bound on the surface added by twisting, recover handedness from the archived coordinates, and compute the corresponding example for a ball swept through four dimensions.',style='small')
end()

pg('What two neighboring slices reveal','A flat measurement gives a lower bound on a curved surface.')
p('Assume K is a bounded regular domain with a compact smooth boundary. Write P for its perimeter, n(p) for its outward unit normal, and J(x,y) = (−y,x) for a quarter-turn. During a small rotation ε, a boundary point p travels by εJp to first order. Its velocity perpendicular to the outline is')
equation(r'v(p)=Jp\cdot n(p).')
p('Overlay the original section and its rotated copy. Count the area belonging to exactly one copy, including both the gained and the lost regions. With | · | denoting planar area and △ the symmetric difference, define')
equation(r'C(K)=\lim_{\epsilon\to0}\frac{|K\,\triangle\,e^{i\epsilon}K|}{|\epsilon|}=\int_{\partial K}|v(p)|\,d\ell.')
p('To see the equality, take a short arc of length dℓ. The moving edge sweeps out a strip of leading width |εv|. Integrating the strip widths gives the displayed limit. This argument uses a smooth embedded boundary and applies separately to the boundaries of any holes. Galerne [4] treats a related overlap derivative for translations.')
heading('The same velocity controls surface area')
p('Parameterize the edge by arc length. The axial tangent to the swept side has a unit component along s and an in-plane component φ′Jp. Its in-plane tangential component drops out of the area element. Hence the side area per unit axial length is')
equation(r'A_{\rm side}^{\prime}(s)=\int_{\partial K}\sqrt{1+\phi^{\prime}(s)^2 v(p)^2}\,d\ell.')
p('A pair of adjacent scans measures q(s), the area belonging to exactly one slice per unit axial separation. Because q(s) = |φ′(s)| C(K), convexity of the function x ↦ √(1+x²) gives')
equation(r'q(s)=\lim_{h\to0}\frac{|K_{s+h}\,\triangle\,K_s|}{|h|},\qquad A_{\rm side}^{\prime}(s)\ \geq\ \sqrt{P^2+q(s)^2}.',15.8)
p('Both sides have units of length. Multiplying by a short axial interval gives an area estimate. Meanwhile the volume of the whole sweep is exactly H|K| by slicing. Reversing the sign of the slip preserves the volume and the area formula. Recovering handedness requires phase-sensitive data.')
end()

pg('Reading the transmission backward','The spindle is the origin for every measurement. Centering each scan separately can erase the evidence of slip.')
p('An eccentric section offers a simple phase marker. If its area centroid is the nonzero complex number c₀, rotation gives c(s) = exp(iφ(s))c₀. The argument of c(s) relative to c₀ recovers the phase modulo one turn. The same rule holds for the mean of a consistently sampled set of contour points.')
heading('A check on the original Squashed Diamond')
p('The v1.0.0 model stores four blocks of 18 slices, each with 360 contour samples [1]. For each slice we averaged its contour points, then ordered the slices <b>within each block</b> by increasing axial coordinate. We took the signed angle between consecutive mean vectors. Block boundaries were excluded because the notebook uses different height indexing when it reverses handedness.')
table([['Archive stack','Recovered mean step in four successive blocks'],['RRRR','+19.996°,  +19.996°,  +19.996°,  +19.996°'],['RLLR','+19.996°,  −19.996°,  −19.996°,  +19.996°']],[102,404])
p('The largest individual within-block deviation from the nominal 20° magnitude was 0.071°. This checks a digital reconstruction with integer-rounded coordinates. The hand changes were inferred from the simulation. A measurement on the wood would require registered scans.')
heading('When a centroid vanishes')
p('At spindle radius r, let f(r,θ) be the indicator of the filled reference slice. For each integer m use the positive-exponent angular Fourier convention below. A change of variable in the integral gives the rotation law [3].')
equation(r'F_m(r,s)=\frac{1}{2\pi}\int_0^{2\pi} {\bf1}_{K_s}(re^{i\theta})e^{im\theta}\,d\theta=e^{im\phi(s)}F_m(r,0).',15.4)
p('Let g be the greatest common divisor of positive m with a nonzero coefficient on a set of radii of positive measure. Two rotations coincide as filled slices, up to zero area, exactly when every active harmonic has the same phase. This requires their angular difference to be a multiple of 2π/g. A centered square has g = 4. A centered disk has no positive harmonic and records no angular phase in its outline.')
p('A continuous sequence can still be unwrapped from a known starting slice. For discrete scans, |Δφ| &lt; π/g between neighbors suffices for a nearest-branch reconstruction when the observable phase is known exactly. A direction reversal preserves the unsigned area signal on page 2 but reverses the signed phase increments.')
end()

pg('From a disk in 3D to a ball in 4D','The same construction gives a numerical prediction across dimensions.')
p('For an n-dimensional section K, let A be a skew-symmetric matrix generating a unit-rate rotation in a chosen coordinate plane. Sweep K into one additional coordinate s. The normal-velocity and side-measure argument on page 2 uses only lengths and orthogonal projections, so it carries over with Jp replaced by Ap.')
equation(r'X(p,s)=(e^{\phi(s)A}p,s)\ \in\ \mathbb{R}^{n+1},\qquad v(p)=\langle Ap,n(p)\rangle.',16)
p('For a disk of radius b with center offset a, v = a sin θ around the edge, so C(K) = 4ab. For a 3D ball of radius b with center a from the rotation axis, v = (Ac)·n, where c is the center. The component of a uniformly sampled spherical normal along Ac/|Ac| is uniform on [−1,1]. This gives C(K) = 2πab². A centered disk or ball has C(K) = 0.')
p('Set u = |κ|a. Divide the lateral measure by the value for a straight extrusion of the same height. In 3D that measure is a surface area. In 4D it is the three-dimensional measure of the side boundary. The exact ratios are')
equation(r'D(u)=\frac{1}{2\pi}\int_0^{2\pi}\sqrt{1+u^2\sin^2\theta}\,d\theta,\qquad B(u)=\frac{1}{2}\left(\sqrt{1+u^2}+\frac{\mathrm{arsinh}(u)}{u}\right).',14.9)
p('The limit at u = 0 is one for both. Taking a = 2, b = 1 and |κ| = ½ gives u = 1. The disk gains <b>21.60%</b> side area and the ball gains <b>14.78%</b> side measure. The flat-slice bound already guarantees a gain of 18.54% for the disk. These values exclude end caps.')
plate('Side_Measure_Comparison.png',164)
p('A 384 × 384 mesh of the one-turn disk sweep gives a side ratio of 1.216009 versus 1.216007 by integration. The companion program also checks the ball formula against integration over the sphere’s normal directions.',style='caption')
p('<b>Two rotations in 4D.</b> A mode with angular orders (m,n) in two orthogonal planes records mα + nβ. Two modes with linearly independent index pairs determine both phase rates locally. A single measurement of α − β leaves their common rotation invisible.')
end()

pg('An experiment on the wood','A physical test can distinguish what the geometry records from what the model assumes.')
heading('A measurement on an existing sculpture')
p('Register a 3D scan to the physical spindle axis or to two independently identified end centers. Extract axial slices and keep their common origin. Estimate each slice’s orientation from its centroid or from its active angular harmonics. Unwrap the phase and estimate the signed slope on each constant-pitch stretch. A full turn over axial distance L predicts |κ| = 2π/L.')
p('Use alternating slices to fit and test the model. Rigidly rotate the fitted reference profile by the inferred angle and compare it with each held-out slice. Record its symmetric-difference area as a fraction of its area. Repeat at two voxel sizes to estimate numerical sensitivity. Persistent residuals reveal where rigid phase slip alone fails to describe the shape.')
p('Measure the scanned lateral area independently on the same axial interval. Compare it with the integral of the page 2 lower bound. Repeat the registration with small plausible spindle offsets. An off-axis disk moving by rotation has the same slices as a disk translated along the same helical centerline. Shape measurements can recover motion relative to a specified axis. Evidence about which transmission produced it comes from the machine.')
heading('A question for the holographic extension')
p('The lathe supplies a physically marked axis. An information model needs its own independently fixed phase reference. A proposed encoding of a mode at depth d and angular order m adds a relative phase −mκd. Comparing two coherently prepared depths predicts a phase difference −mκ(d₂−d₁). The gravitational question is what selects κ and provides that phase reference. The holographic principle supplies no value for κ [6].')
p('Constant slip belongs to the established geometry of screw motion [2]. Historical ornamental lathes used spiral gearing and eccentric cutting attachments [5]. We propose studying the inverse problem across dimensions, starting with the traces and artifacts of this particular machine.',style='small')
heading('Sources and reproducibility')
refs=[
('[1] D. C. Youvan, <i>An Exocentric Derivative for Any Object</i>, Example 20. ',link('Mathematica listing','https://www.youvan.com/Source_Code_PDF/20.pdf')+' · '+link('Python port and numerical archive, v1.0.0','https://github.com/DougYouvan/exocentric-lathe/releases/tag/v1.0.0')+'.'),
('[2] I. Kh. Sabitov, <i>Surface of screw motion</i>, Encyclopedia of Mathematics. ',link('Entry','https://encyclopediaofmath.org/wiki/Surface_of_screw_motion')+'.'),
('[3] B. S. Reddy and B. N. Chatterji, image registration using Fourier phase, IEEE Transactions on Image Processing 5 (1996), 1266–1271. ',link('DOI','https://doi.org/10.1109/83.506761')+'.'),
('[4] B. Galerne, perimeter via the covariogram, Image Analysis &amp; Stereology 30 (2011), 39–51. ',link('Paper','https://www.dlib.si/stream/URN%3ANBN%3ASI%3ADOC-U2TUZYJZ/6d4991c4-7c58-4afe-a272-64fc70a6e98b/PDF')+'.'),
('[5] Science Museum Group, historical ornamental turning equipment. ',link('Spiral apparatus','https://collection.sciencemuseumgroup.org.uk/objects/co47995')+' · '+link('Eccentric cutting frame','https://collection.sciencemuseumgroup.org.uk/objects/co46300')+'.'),
('[6] G. ’t Hooft, <i>Dimensional Reduction in Quantum Gravity</i> (1993). ',link('arXiv','https://arxiv.org/abs/gr-qc/9310026')+'.')]
for a,b in refs:p(a+b,'ref',after=4)
end()
c.save()
