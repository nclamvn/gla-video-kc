import cairo, sys, importlib
import chars4 as C
W,H=2400,1100
s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s); c.set_source_rgb(1,.97,.92); c.paint()
items=[('tun','cuoi','hoan_ho'),('mai','cuoi','hoan_ho'),('tun','vui','dung'),('mai','vui','vay'),('tun','venh','like'),('mai','bankhoan','nghi'),('ba','vui','dung'),('lan','vui','chi')]
for i,(w,e,p) in enumerate(items):
    x=180+ (i%4)*560; y=520+ (i//4)*540
    C.ANIM_T=0.5; C.draw(c,w,x,y,1.45,e,0,p,seed=i)
s.write_to_png('/tmp/v3_test.png')
