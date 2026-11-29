"""Librería de plantillas visuales de L'Essence (carruseles, fotos, historias, portadas y Reels)."""
import os, math, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageChops
from datos import FD

ROOT = os.path.dirname(os.path.abspath(__file__))
CREAM=(245,239,224); INK=(17,17,17); GOLD=(184,155,94); GREY=(95,90,80); LINE=(217,210,190)

# ---------------- fuentes ----------------
def _fp(name):
    p=os.path.join(ROOT,"fuentes",name)
    if os.path.exists(p): return p
    for base in ("/usr/share/fonts/truetype/google-fonts/ofl/crimsontext/","/usr/share/fonts/truetype/google-fonts/ofl/montserrat/"):
        if os.path.exists(base+name): return base+name
    raise FileNotFoundError(name)
_fc={}
def serif(size,style="Regular"):
    k=("s",size,style)
    if k not in _fc: _fc[k]=ImageFont.truetype(_fp(f"CrimsonText-{style}.ttf"),size)
    return _fc[k]
def sans(size,w=500):
    k=("m",size,w)
    if k not in _fc:
        f=ImageFont.truetype(_fp("Montserrat[wght].ttf"),size)
        try: f.set_variation_by_axes([w])
        except Exception: pass
        _fc[k]=f
    return _fc[k]
_m=ImageDraw.Draw(Image.new("RGB",(10,10)))
def width(t,f,sp=0): return _m.textlength(t,font=f) if sp==0 else sum(_m.textlength(c,font=f) for c in t)+sp*(len(t)-1)
def ctext(d,cx,y,t,f,fill,sp=0):
    x=cx-width(t,f,sp)/2
    if sp==0: d.text((x,y),t,font=f,fill=fill); return
    for c in t: d.text((x,y),c,font=f,fill=fill); x+=_m.textlength(c,font=f)+sp
def fit(t,maker,size,maxw,sp=0):
    f=maker(size)
    while width(t,f,sp)>maxw and size>24: size-=2; f=maker(size)
    return f
def wrap(text,font,maxw):
    lines=[];cur=""
    for w in text.split():
        t=(cur+" "+w).strip()
        if width(t,font)<=maxw: cur=t
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines

# ---------------- productos ----------------
_pc={}
def _normalize(im):
    w,h=im.size; px=im.load()
    s=[px[x,y] for x in range(0,w,5) for y in (0,1,h-2,h-1)]+[px[x,y] for y in range(0,h,5) for x in (0,1,w-2,w-1)]
    bg=[sorted(c[i] for c in s)[len(s)//2] for i in range(3)]
    if min(bg)>=190:
        im=Image.merge("RGB",[b.point(lambda v,g=g:min(255,int(v*255/g))) for b,g in zip(im.split(),bg)])
    im=im.point(lambda v:255 if v>=244 else v)
    return ImageChops.multiply(im,Image.new("RGB",im.size,CREAM))
def product(key,bw,bh):
    k=(key,bw,bh)
    if k in _pc: return _pc[k]
    im=_normalize(Image.open(os.path.join(ROOT,"productos",key+".jpg")).convert("RGB"))
    diff=ImageChops.difference(im,Image.new("RGB",im.size,CREAM)).convert("L").point(lambda v:255 if v>28 else 0)
    bb=diff.getbbox()
    if bb: im=im.crop(bb)
    sc=min(bw/im.width,bh/im.height)
    im=im.resize((max(1,int(im.width*sc)),max(1,int(im.height*sc))),Image.LANCZOS).convert("RGBA")
    _pc[k]=im; return im
def paste_c(base,im,cx,cy):
    base.paste(im.convert("RGB") if base.mode=="RGB" else im,(int(cx-im.width/2),int(cy-im.height/2)))

# ---------------- nombres ----------------
SPEC={"Eau de Parfum":"Eau de Parfum","EDP":"Eau de Parfum","Eau de Toilette":"Eau de Toilette","EDT":"Eau de Toilette"}
def parts(key):
    _,marca,full,price,_p=FD[key]
    name=full
    if name.startswith(marca+" "): name=name[len(marca)+1:]
    spec=""
    for suf in ("Eau de Parfum","Eau de Toilette","EDP","EDT"):
        if name.endswith(" "+suf): spec=SPEC[suf]; name=name[:-len(suf)-1]; break
    name=name.replace("Club De Nuit","Club de Nuit")
    return marca.upper(),name,spec
def money(key): return "${:,.0f}".format(FD[key][3]).replace(",",".")
def brandline(key):
    b,n,s=parts(key); return b+("  ·  "+s.upper() if s else "")

# ---------------- lienzos ----------------
def canvas(w,h,border=True):
    im=Image.new("RGB",(w,h),CREAM); d=ImageDraw.Draw(im)
    if border: d.rectangle((36,36,w-36,h-36),outline=GOLD,width=2)
    return im,d
def arrow(d,cx,y):
    d.line((cx-60,y,cx+60,y),fill=GOLD,width=3); d.line((cx+45,y-13,cx+60,y),fill=GOLD,width=3); d.line((cx+45,y+13,cx+60,y),fill=GOLD,width=3)
def pill(d,cx,y,text,w=560,h=90):
    d.rounded_rectangle((cx-w/2,y,cx+w/2,y+h),radius=h//2,fill=INK)
    ctext(d,cx,y+h*0.27,text,sans(26,600),CREAM,sp=4)
def row_bottles(im,keys,cy,size,gap_w=900,cx=540):
    n=len(keys); step=min(size*1.15,gap_w/n)
    for i,k in enumerate(keys):
        paste_c(im,product(k,int(step*0.9),size),cx+(i-(n-1)/2)*step,cy)

# ---------------- carruseles (1080x1350) ----------------
def carousel_cover(l1,l2,sub,keys):
    W,H=1080,1350; im,d=canvas(W,H)
    ctext(d,W/2,110,"L'ESSENCE",sans(30,600),INK,sp=10)
    ctext(d,W/2,200,l1,fit(l1,lambda s:serif(s,"SemiBold"),150,940),INK)
    ctext(d,W/2,370,l2,fit(l2,lambda s:serif(s,"Italic"),120,940),GOLD)
    row_bottles(im,keys,740,360)
    ctext(d,W/2,1010,sub,sans(22,500),GREY,sp=3)
    ctext(d,W/2,1150,"DESLIZA PARA VERLOS",sans(26,600),INK,sp=6); arrow(d,W/2,1225)
    return im
def carousel_item(i,n,key):
    W,H=1080,1350; im,d=canvas(W,H)
    d.text((80,78),"L'ESSENCE",font=sans(24,600),fill=INK)
    t=f"0{i} / 0{n}"; d.text((W-80-width(t,sans(24,600)),78),t,font=sans(24,600),fill=GOLD)
    paste_c(im,product(key,640,660),W/2,490)
    b,name,spec=parts(key)
    ctext(d,W/2,860,brandline(key),sans(24,600),GOLD,sp=5)
    ctext(d,W/2,910,name,fit(name,lambda s:serif(s,"SemiBold"),96,920),INK)
    ctext(d,W/2,1050,money(key),serif(130,"Italic"),INK)
    ctext(d,W/2,1255,"100% ORIGINAL  ·  PÍDELO POR WHATSAPP",sans(22,600),INK,sp=5)
    return im
def carousel_close(l1,l2,lines,keys,note):
    W,H=1080,1350; im,d=canvas(W,H)
    ctext(d,W/2,190,l1,fit(l1,lambda s:serif(s,"SemiBold"),150,940),INK)
    ctext(d,W/2,340,l2,fit(l2,lambda s:serif(s,"Italic"),130,940),GOLD)
    d.line((W/2-80,580,W/2+80,580),fill=GOLD,width=3)
    for k,l in enumerate(lines): ctext(d,W/2,640+k*60,l,sans(36,400),INK)
    n=len(keys); step=(W-160)/n
    for i,k in enumerate(keys): paste_c(im,product(k,170,200),80+step*(i+0.5),985)
    ctext(d,W/2,1130,note,sans(22,600),INK,sp=3)
    ctext(d,W/2,1255,"L'ESSENCE  ·  PERFUMES ORIGINALES",sans(22,600),GOLD,sp=6)
    return im
# ---------------- foto individual (1080x1350) ----------------
def photo_post(key,kicker=None):
    W,H=1080,1350; im,d=canvas(W,H)
    if kicker:
        ctext(d,W/2,64,kicker,fit(kicker,lambda s:serif(s,"Italic"),84,900),GOLD)
        ctext(d,W/2,160,"L'ESSENCE",sans(24,600),INK,sp=8)
        cy,bh,off=525,560,0
    else:
        ctext(d,W/2,90,"L'ESSENCE",sans(30,600),INK,sp=10)
        cy,bh,off=510,660,50
    paste_c(im,product(key,640,bh),W/2,cy)
    b,name,spec=parts(key)
    ctext(d,W/2,810+off,brandline(key),sans(24,600),GOLD,sp=5)
    ctext(d,W/2,858+off,name,fit(name,lambda s:serif(s,"SemiBold"),100,920),INK)
    ctext(d,W/2,985+off,money(key),serif(118,"Italic"),INK)
    ctext(d,W/2,1262,"100% ORIGINAL  ·  PÍDELO POR WHATSAPP",sans(22,600),INK,sp=5)
    return im
# ---------------- historias (1080x1920) ----------------
SW,SH=1080,1920
def story_ficha(key,label="PERFUME DEL DÍA"):
    im,d=canvas(SW,SH)
    ctext(d,SW/2,300,label,sans(32,600),GOLD,sp=12)
    paste_c(im,product(key,780,800),SW/2,800)
    b,name,spec=parts(key)
    ctext(d,SW/2,1215,brandline(key),sans(26,600),GOLD,sp=6)
    ctext(d,SW/2,1262,name,fit(name,lambda s:serif(s,"SemiBold"),140,920),INK)
    ctext(d,SW/2,1425,money(key),serif(110,"Italic"),INK)
    pill(d,SW/2,1570,"PÍDELO POR WHATSAPP")
    return im
def story_poll(title,kicker,a,b,la,lb):
    im,d=canvas(SW,SH)
    ctext(d,SW/2,290,kicker,sans(26,600),GOLD,sp=8)
    ctext(d,SW/2,360,title,fit(title,lambda s:serif(s,"Italic"),140,900),INK)
    paste_c(im,product(a,440,560),290,890); paste_c(im,product(b,440,560),790,890)
    ctext(d,290,1210,la,sans(34,600),INK,sp=8); ctext(d,790,1210,lb,sans(34,600),INK,sp=8)
    return im
def draw_gift(d,cx,cy,col=INK):
    w=12
    d.rectangle((cx-130,cy-10,cx+130,cy+150),outline=col,width=w)
    d.rectangle((cx-150,cy-70,cx+150,cy-10),outline=col,width=w)
    d.line((cx,cy-70,cx,cy+150),fill=col,width=w)
    d.ellipse((cx-90,cy-150,cx-5,cy-70),outline=col,width=w); d.ellipse((cx+5,cy-150,cx+90,cy-70),outline=col,width=w)
def draw_sparkle(d,cx,cy,r,col=INK,w=12):
    pts=[(0,-r),(r*.2,-r*.2),(r,0),(r*.2,r*.2),(0,r),(-r*.2,r*.2),(-r,0),(-r*.2,-r*.2)]
    pts=[(cx+x,cy+y) for x,y in pts]; d.line(pts+[pts[0]],fill=col,width=w,joint="curve")
def story_poll_text(title,kicker,icon="gift"):
    im,d=canvas(SW,SH)
    ctext(d,SW/2,290,kicker,sans(26,600),GOLD,sp=8)
    ctext(d,SW/2,360,title,fit(title,lambda s:serif(s,"Italic"),140,900),INK)
    if icon=="gift": draw_gift(d,SW/2,780)
    return im
def story_tip(title,points):
    im,d=canvas(SW,SH)
    ctext(d,SW/2,300,"TIP L'ESSENCE",sans(30,600),GOLD,sp=12)
    f=fit(title,lambda s:serif(s,"Italic"),130,900); lines=wrap(title,f,900) if width(title,f)>900 else [title]
    y=380
    for l in lines: ctext(d,SW/2,y,l,f,INK); y+=int(f.size*1.05)
    y+=90
    for i,p in enumerate(points,1):
        d.ellipse((110,y,200,y+90),outline=GOLD,width=3); ctext(d,155,y+14,str(i),serif(58,"SemiBold"),INK)
        ft=sans(36,500); ls=wrap(p,ft,720)
        for j,l in enumerate(ls): d.text((250,y+6+j*52),l,font=ft,fill=INK)
        y+=max(150,len(ls)*52+70)
    ctext(d,SW/2,1700,"L'ESSENCE  ·  PERFUMES ORIGINALES",sans(24,600),GOLD,sp=6)
    return im
def story_text(kicker,title,body,footer="ENVÍOS A TODA COLOMBIA",space_after=0):
    im,d=canvas(SW,SH)
    ctext(d,SW/2,420,kicker,sans(30,600),GOLD,sp=12)
    f=fit(title,lambda s:serif(s,"Italic"),150,900); lines=wrap(title,f,900) if width(title,f)>900 else [title]
    y=520
    for l in lines: ctext(d,SW/2,y,l,f,INK); y+=int(f.size*1.05)
    y+=40; d.line((SW/2-80,y,SW/2+80,y),fill=GOLD,width=3); y+=60
    fb=sans(38,400)
    for l in wrap(body,fb,820): ctext(d,SW/2,y,l,fb,GREY); y+=60
    ctext(d,SW/2,1640,footer,sans(26,600),GOLD,sp=6)
    return im
def story_aviso(cover_path,kicker="NUEVA PUBLICACIÓN"):
    im,d=canvas(SW,SH)
    ctext(d,SW/2,260,kicker,sans(32,600),GOLD,sp=12)
    c=Image.open(cover_path).convert("RGB"); c=c.resize((800,int(800*c.height/c.width)),Image.LANCZOS)
    x=(SW-800)//2; y=420
    d.rectangle((x-6,y-6,x+806,y+c.height+6),outline=GOLD,width=3); im.paste(c,(x,y))
    ctext(d,SW/2,y+c.height+90,"YA EN NUESTRO PERFIL",sans(30,600),INK,sp=8)
    ctext(d,SW/2,y+c.height+150,"Desliza y descubre",serif(70,"Italic"),GOLD)
    return im
def story_review():
    im,d=canvas(SW,SH)
    ctext(d,SW/2,300,"LO QUE DICEN",sans(30,600),GOLD,sp=12); ctext(d,SW/2,360,"nuestros clientes",serif(120,"Italic"),INK)
    d.rounded_rectangle((120,620,960,1500),radius=36,fill=(255,255,255),outline=GOLD,width=3)
    ctext(d,SW/2,1050,"Pega aquí la captura",sans(30,400),(190,180,150))
    ctext(d,SW/2,1580,"GRACIAS POR CONFIAR EN L'ESSENCE",sans(24,600),GOLD,sp=6)
    return im
# ---------------- portadas de destacadas ----------------
def cover_product(key):
    im,d=canvas(SW,SH,border=False); d.ellipse((SW/2-330,SH/2-330,SW/2+330,SH/2+330),outline=GOLD,width=4)
    paste_c(im,product(key,340,430),SW/2,SH/2); return im
def cover_icon(kind):
    im,d=canvas(SW,SH,border=False); d.ellipse((SW/2-330,SH/2-330,SW/2+330,SH/2+330),outline=GOLD,width=4)
    if kind=="gift": draw_gift(d,SW/2,SH/2)
    else: draw_sparkle(d,SW/2,SH/2,170); draw_sparkle(d,SW/2+150,SH/2-150,55,w=10)
    return im

# ---------------- Reels (1080x1920, 30 fps) ----------------
FPS=30
def _clamp(x): return max(0,min(1,x))
def _ease(x): x=_clamp(x); return 1-(1-x)**3
def _pop(x):
    x=_clamp(x); c=1.70158*1.4; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def _seg(t,a,b): return _clamp((t-a)/(b-a))
def _timg(t,f,fill,sp=0):
    w=int(width(t,f,sp))+40; h=int(f.size*1.5)
    im=Image.new("RGBA",(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); x=20
    if sp==0: d.text((x,10),t,font=f,fill=fill)
    else:
        for c in t: d.text((x,10),c,font=f,fill=fill); x+=_m.textlength(c,font=f)+sp
    return im
def _put(b,im,cx,cy,alpha=1.0,scale=1.0):
    if alpha<=0 or scale<=0: return
    if scale!=1.0: im=im.resize((max(1,int(im.width*scale)),max(1,int(im.height*scale))),Image.LANCZOS)
    if alpha<1.0: im=im.copy(); im.putalpha(im.getchannel("A").point(lambda v:int(v*alpha)))
    b.alpha_composite(im,(int(cx-im.width/2),int(cy-im.height/2)))
def render_reel(spec,out):
    W,H=SW,SH; tc={}
    def T(t,f,fill,sp=0):
        k=(t,f.size,fill,sp,id(f))
        if k not in tc: tc[k]=_timg(t,f,fill,sp)
        return tc[k]
    keys=spec["items"]; n=len(keys)
    BIG={k:product(k,640,780) for k in keys}; SMALL={k:product(k,205,300) for k in keys}
    def base(): return Image.new("RGBA",(W,H),CREAM+(255,))
    def brand(b): _put(b,T("L'ESSENCE",sans(30,600),INK,10),W/2,150)
    h1,h2=spec["hook1"],spec["hook2"]
    f1=fit(h1,lambda s:serif(s,"SemiBold"),170,920); f2=fit(h2,lambda s:serif(s,"Italic"),160,920)
    def hook(t):
        b=base(); brand(b)
        _put(b,T(spec["kicker"],sans(30,600),GOLD,10),W/2,520,_ease(_seg(t,.1,.7)))
        e=_ease(_seg(t,.3,.9)); _put(b,T(h1,f1,INK),W/2,700,e,.9+.1*e)
        e=_ease(_seg(t,.6,1.2)); _put(b,T(h2,f2,GOLD),W/2,880,e,.9+.1*e)
        lw=int(200*_ease(_seg(t,.9,1.5))); ImageDraw.Draw(b).line((W/2-lw,1010,W/2+lw,1010),fill=GOLD+(255,),width=3)
        m=min(n,4); step=min(340,900/m)
        for i,k in enumerate(keys[:m]):
            s=_ease(_seg(t,1.0+i*.25,1.7+i*.25)); _put(b,SMALL[k],W/2+(i-(m-1)/2)*step,1330+(1-s)*120,s)
        return b
    def item(idx,k):
        brandl=brandline(k); _,name,_s=parts(k); fn=fit(name,lambda s:serif(s,"SemiBold"),160,940); price=money(k)
        def f(t):
            b=base(); brand(b)
            _put(b,T(f"{idx+1} / {n}",sans(34,600),GOLD,12),W/2,330,_ease(_seg(t,0,.5)))
            s=_ease(_seg(t,.1,.8)); _put(b,BIG[k],W/2,810+(1-s)*160,s,.92+.08*s)
            _put(b,T(brandl,sans(26,600),GOLD,6),W/2,1270,_ease(_seg(t,.7,1.2)))
            _put(b,T(name,fn,INK),W/2,1380,_ease(_seg(t,.8,1.4)))
            pp=_seg(t,1.3,1.9); _put(b,T(price,serif(120,"Italic"),INK),W/2,1545,_ease(pp*1.5),max(.01,_pop(pp)) if pp>0 else 0)
            dd=ImageDraw.Draw(b)
            for j in range(n):
                r=12 if j==idx else 8; col=GOLD+(255,) if j==idx else (200,190,165,255); cx=W/2+(j-(n-1)/2)*50
                dd.ellipse((cx-r,1700-r,cx+r,1700+r),fill=col)
            return b
        return f
    def cta(t):
        b=base(); brand(b)
        e=_ease(_seg(t,.1,.8)); _put(b,T(spec.get("cta1","Pídelos por"),serif(150,"SemiBold"),INK),W/2,640,e,.92+.08*e)
        e=_ease(_seg(t,.4,1.1)); _put(b,T(spec.get("cta2","WhatsApp"),serif(190,"Italic"),GOLD),W/2,830,e,.92+.08*e)
        s=_ease(_seg(t,.9,1.5)); dd=ImageDraw.Draw(b)
        dd.rounded_rectangle((220,1010,860,1120),radius=55,fill=INK+(int(255*s),))
        _put(b,T("ESCRÍBENOS Y TE ASESORAMOS",sans(26,600),CREAM,4),W/2,1065,s)
        if spec.get("note"): _put(b,T(spec["note"],sans(26,600),GOLD,5),W/2,1210,_ease(_seg(t,1.1,1.7)))
        _put(b,T("Medellín  ·  Envíos a toda Colombia",sans(30,400),GREY),W/2,1300,_ease(_seg(t,1.2,1.8)))
        _put(b,T("PERFUMES 100% ORIGINALES",sans(26,600),GOLD,8),W/2,1385,_ease(_seg(t,1.4,2.0)))
        m=min(n,4); step=min(340,900/m)
        for i,k in enumerate(keys[:m]):
            s2=_ease(_seg(t,1.2+i*.2,1.9+i*.2)); _put(b,SMALL[k],W/2+(i-(m-1)/2)*step,1600+(1-s2)*80,s2*.9)
        return b
    scenes=[(2.8,hook)]+[(3.2,item(i,k)) for i,k in enumerate(keys)]+[(3.2,cta)]
    XF=.3; starts=[];s=0
    for dur,_ in scenes: starts.append(s); s+=dur
    total=s; nf=int(total*FPS)
    cmd=["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
         "-c:v","libx264","-pix_fmt","yuv420p","-crf","19","-preset","medium","-movflags","+faststart",out]
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    for i in range(nf):
        T_=i/FPS
        for j,(dur,fn) in enumerate(scenes):
            if T_<starts[j]+dur or j==len(scenes)-1:
                t=T_-starts[j]; b=fn(t)
                if j<len(scenes)-1 and t>dur-XF: b=Image.blend(b,scenes[j+1][1](0.0),(t-(dur-XF))/XF)
                break
        p.stdin.write(b.convert("RGB").tobytes())
    p.stdin.close(); p.wait(); return total
