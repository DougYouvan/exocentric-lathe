# 1. From stagecoach parts to Helical Wood

[Download deposit 01 with its code and figures](https://github.com/DougYouvan/exocentric-lathe/releases/download/v1.1.0/01-workshop.zip)

Douglas C. Youvan built a duplicating lathe to make stagecoach parts. In his account, the tracer followed a template on one side and the blade cut the workpiece on the other. Two changes produced the sculptures he called *Helical Wood*. He placed the template away from the rotation axis and introduced a steady phase slip in the mechanical transmission. The physical lathe operates without a computer.

Imagine a straight round pipe mounted off-axis. Every reference revolution brings the same high point back to the tracer. The transmission places the corresponding cut at a slightly different azimuth on the next revolution. Axial feed writes the accumulated difference along the stock.

## From gear motion to pitch

Let $f>0$ be axial feed per reference turn, $\delta$ the signed phase gained per turn in radians, $s$ axial position, and $e$ the offset of an identifiable feature. Choose the angular origin at the starting slice. For constant increments,

$$
\kappa=\delta/f,\qquad \phi(s)=\kappa s,\qquad
X(s)=(e\cos\phi(s),e\sin\phi(s),s),\qquad P=2\pi/|\kappa|.
$$

The pitch formula assumes nonzero slip. For example, 1° gained per turn with 1 mm of feed per turn gives 360 mm per winding. Reversing the slip reverses handedness. Zero slip leaves the feature at a constant azimuth. A centered circular outline conceals rotation, while an off-axis circle records it in the motion of its center.

If $K$ is the effective filled cross-section after tracing and cutting, its slice at height $s$ is $K_s=e^{i\phi(s)}K$. The cutter geometry matters when identifying $K$ from a template. The ideal circular example describes the orbit and does not determine a particular blade’s contact geometry.

## Two distinct planar experiments

A flat follower against an ideal eccentric circular pipe reads $a+e\cos\theta$. Drive the reference three times per output-disk turn and use a radial point cutter. The disk receives $r(\varphi)=a+e\cos(3\varphi)$, with $a>e>0$ in the drawing. Alternatively, look sideways at the 3D helix. One lateral coordinate plotted against feed is $x(s)=e\cos(\kappa s)$. The first curve closes around the spindle. The horizontal coordinate of the second records axial travel.

![Three-lobed disk trace and the sinusoidal elevation of a helix](planar.svg)

## Historical neighbors

The Science Museum Group documents spiral gearing on ornamental lathes and eccentric cutting attachments. Classical screw-motion surfaces describe the constant-feed geometric sweep. Youvan’s account supplies the particular route from stagecoach duplication to sculpture. These historical references establish context for the instrument.

[Spiral apparatus](https://collection.sciencemuseumgroup.org.uk/objects/co47995) · [Eccentric cutting frame](https://collection.sciencemuseumgroup.org.uk/objects/co46300) · [Surface of screw motion](https://encyclopediaofmath.org/wiki/Surface_of_screw_motion)

[Return to the research series](README.md)
