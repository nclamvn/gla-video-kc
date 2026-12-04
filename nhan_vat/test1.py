import cairo, sys
sys.path.insert(0, '/home/claude/qb/cast')
import chars2 as C2
W,H=1800,900
sf=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); ctx=cairo.Context(sf); ctx.set_source_rgb(1,0.97,0.92); ctx.paint()
for i,(who,x) in enumerate([("mai",300),("tun",650),("ba",1050),("lan",1450)]):
    C2.draw(ctx, who, x, 820, 1.4, "vui", 0, "dung", seed=i)
sf.write_to_png('/home/claude/qb/cast/t1.png')
