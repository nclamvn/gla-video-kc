import cairo
import chars3 as C, importlib.util
spec=importlib.util.spec_from_file_location('old','chars3_v2_goc.py'); O=importlib.util.module_from_spec(spec); spec.loader.exec_module(O)
W,H=2400,1240; S=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(S); c.set_source_rgb(1,.97,.92); c.paint()
def T(s,x,y,size,bold=True,col=(.1,.1,.1),al='l'):
    c.select_font_face('Be Vietnam Pro',0,1 if bold else 0); c.set_font_size(size); w=c.text_extents(s).x_advance
    c.set_source_rgb(*col); c.move_to(x-(w/2 if al=='c' else 0),y); c.show_text(s); c.new_path()
T('Bộ nhân vật v2 chỉnh: thấp hơn, tay thả lỏng',70,90,58)
T('Giữ nguyên mặt, tóc, trang phục của bản cũ. Thân và chân ngắn lại khoảng 13%, tay chếch ra khỏi thân.',70,145,30,False,(.42,.42,.4))
C.ANIM_T=O.ANIM_T=.5
ppl=[('mai','Mai'),('tun','Tũn'),('ba','Bà nội'),('lan','Cô Lan')]
for i,(w,n) in enumerate(ppl):
    x=180+i*600
    O.draw(c,w,x,640,1.25,'vui',0,'dung',seed=i); C.draw(c,w,x+260,640,1.25,'vui',0,'dung',seed=i)
    T('cũ',x,690,26,False,(.42,.42,.4),'c'); T('mới',x+260,690,26,True,(.1,.1,.1),'c'); T(n,x+130,740,40,True,(.1,.1,.1),'c')
for i,p in enumerate(['dung','vay','chi','nghi','like','hoan_ho','om']):
    for k,w in enumerate(('tun','mai')):
        C.draw(c,w,110+i*330+k*150,1180,0.95,'cuoi' if p=='hoan_ho' else ('bankhoan' if p=='nghi' else 'vui'),0,p,seed=i+k)
S.write_to_png('bo_nhan_vat_v2b.png')
