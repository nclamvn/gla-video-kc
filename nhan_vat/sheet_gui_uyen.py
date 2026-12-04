import cairo, chars3 as C
W,H=2400,1240; S=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(S); c.set_source_rgb(1,.97,.92); c.paint()
INK=(0x3D/255,0x29/255,0x5C/255); SUB=(.42,.36,.52)
def T(s,x,y,size,bold=True,col=INK,al='l'):
    c.select_font_face('Nunito',0,1 if bold else 0); c.set_font_size(size); w=c.text_extents(s).x_advance
    c.set_source_rgb(*col); c.move_to(x-(w/2 if al=='c' else 0),y); c.show_text(s); c.new_path()
T('Bộ nhân vật · Đi Học Thời AI',70,90,58)
T('Dùng chung cho mọi video. Nét chibi, trang phục Việt Nam, không dùng ảnh AI.',70,145,30,False,SUB)
C.ANIM_T=.5
ppl=[('mai','Mai','lớp 5, người giải thích, bình tĩnh'),('tun','Tũn','lớp 2, hay đoán sai, hay hỏi'),('ba','Bà nội','đặt việc trong câu chuyện'),('lan','Cô Lan','người bán hoa quả, cân và đọc số')]
for i,(w,n,r) in enumerate(ppl):
    x=300+i*600
    C.draw(c,w,x,640,1.35,'vui',0,'dung',seed=i)
    T(n,x,720,42,True,INK,'c'); T(r,x,765,26,False,SUB,'c')
T('Tư thế và biểu cảm',70,880,34)
for i,p in enumerate(['dung','vay','chi','nghi','like','hoan_ho','om']):
    for k,w in enumerate(('tun','mai')):
        C.draw(c,w,110+i*330+k*150,1200,0.92,'cuoi' if p=='hoan_ho' else ('bankhoan' if p=='nghi' else 'vui'),0,p,seed=i+k)
S.write_to_png('bo_nhan_vat_gui_doi_tac.png')
