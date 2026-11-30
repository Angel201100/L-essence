"""Genera todo el material del Lote 1 de L'Essence. Uso: python build_lote.py [estaticos|reels]"""
import os, sys, shutil, datetime as dt
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lessence as L
from datos import FD, pieces, C, END, tagline, short
OUT=os.environ.get("LESSENCE_OUT","salida"); D=dt.date
DIAS=["lun","mar","mie","jue","vie","sab","dom"]
def slug(t):
    t=t.lower()
    for a,b in (("á","a"),("é","e"),("í","i"),("ó","o"),("ú","u"),("ñ","n"),("ü","u")): t=t.replace(a,b)
    return "".join(c if c.isalnum() else "-" for c in t).strip("-").replace("--","-")
def dayfolder(d,week):
    p=os.path.join(OUT,week,f"{d.isoformat()}_{DIAS[d.weekday()]}"); os.makedirs(p,exist_ok=True); return p
def weekname(d):
    if d<D(2026,12,7): return "semana-0-lanzamiento"
    return f"semana-{(d-D(2026,12,7)).days//7+1}"
def save(im,path): im.convert("RGB").save(path,"JPEG",quality=95,subsampling=0,optimize=True)
LEAD={"Ariana Grande":"ARIANA GRANDE"}
# ----------------------------------------------------------------- feed
REEL_SPECS={
 1:dict(kicker="SERIE AHLI",hook1="Colección Ahli",hook2="Parte 1 de 3",note="SIGUE LA SERIE: PARTES 2 Y 3"),
 4:dict(kicker="ARIANA GRANDE",hook1="Tres Ariana",hook2="tres opciones"),
 6:dict(kicker="ANOTHER LAB",hook1="Cuatro frascos",hook2="cuatro destinos"),
 9:dict(kicker="AL HARAMAIN",hook1="L'Aventure",hook2="4 versiones"),
 11:dict(kicker="SERIE AHLI",hook1="Colección Ahli",hook2="Parte 2 de 3",note="MUY PRONTO: PARTE 3"),
 14:dict(kicker="ARIANA GRANDE",hook1="Thank U, Next",hook2="vs 2.0",note="¿CUÁL PREFIERES? COMENTA"),
 16:dict(kicker="SERIE AHLI",hook1="Colección Ahli",hook2="Parte 3 de 3",note="¿CUÁL FUE TU FAVORITA?"),
 19:dict(kicker="CLÁSICOS",hook1="3 clásicos",hook2="desde $160.000"),
}
CAROUSEL={ # id -> (l1,l2,sub,cierre1,cierre2,note)
 2:("Elige tu","Ariana Grande","4 FRAGANCIAS  ·  100% ORIGINALES","¿Cuál es","tu Ariana?","GUARDA ESTA PUBLICACIÓN PARA TU LISTA DE REGALOS"),
 7:("Amber Oud","de Al Haramain","5 VERSIONES  ·  100% ORIGINALES","¿Cuál es","tu Amber Oud?","GUARDA ESTA PUBLICACIÓN PARA TU LISTA DE REGALOS"),
 12:("Del día","a la noche","AFNAN 9 AM Y 9 PM  ·  100% ORIGINALES","¿Día o","noche?","GUARDA ESTA PUBLICACIÓN PARA TU LISTA DE REGALOS"),
 17:("Club de Nuit","de Armaf","4 FRAGANCIAS  ·  100% ORIGINALES","Estrena","en 2027","GUARDA ESTA PUBLICACIÓN PARA ESTRENAR PERFUME"),
}
PHOTO_KICK={13:"Feliz Navidad",18:"Feliz Año Nuevo"}
def build_static():
    covers={}
    # ---- feed del lote 1 ----
    for pid,fecha,fmt,title,keys in pieces:
        folder=dayfolder(fecha,weekname(fecha)); base=f"{pid:02d}_{slug(title)[:40]}"
        cap=C[pid]+END+"\n\n"+tagline(keys)
        open(os.path.join(folder,"caption.txt"),"w",encoding="utf-8").write(cap+"\n")
        if fmt=="Carrusel":
            l1,l2,sub,c1,c2,note=CAROUSEL[pid]; n=len(keys)
            imgs=[L.carousel_cover(l1,l2,sub,keys)]+[L.carousel_item(i+1,n,k) for i,k in enumerate(keys)]+[L.carousel_close(c1,c2,["Escríbenos por WhatsApp","y te ayudamos a elegir","tu perfume ideal."],keys,note)]
            for i,im in enumerate(imgs,1): save(im,os.path.join(folder,f"carrusel_{pid:02d}_lamina-{i}.jpg"))
            covers[pid]=os.path.join(folder,f"carrusel_{pid:02d}_lamina-1.jpg")
        elif fmt=="Foto individual":
            save(L.photo_post(keys[0],PHOTO_KICK.get(pid)),os.path.join(folder,f"foto_{base}.jpg"))
    # ---- historias lote 1 ----
    def st(fecha,slugname,im): 
        f=dayfolder(fecha,weekname(fecha)); n=len([x for x in os.listdir(f) if x.startswith("historia_")])+1
        save(im,os.path.join(f,f"historia_{n}_{slugname}.jpg"))
    cov=lambda pid:covers[pid]
    TIPS={
     "dondeaplicar":("Dónde aplicar tu perfume",["Sobre piel limpia e hidratada, se fija mejor.","Puntos de pulso: muñecas, cuello y detrás de las orejas.","No frotes las muñecas: deja que se seque solo."]),
     "guardar":("Cómo guardar tu perfume",["Lejos del sol y del calor directo.","Evita el baño: la humedad y los cambios de temperatura lo afectan.","Guárdalo en su caja y con la tapa bien cerrada."]),
     "edpedt":("Eau de Parfum vs Eau de Toilette",["Eau de Parfum: mayor concentración de esencia, suele durar más.","Eau de Toilette: más ligera y fresca.","La diferencia es la concentración, no la calidad."]),
     "original":("Cómo saber si un perfume es original",["Cómpralo en una tienda de confianza que te dé información clara.","Revisa que el empaque esté sellado y bien terminado.","Desconfía de precios demasiado bajos y de errores de ortografía en la caja."]),
    }
    PDD=lambda k:L.story_ficha(k)
    S=[ # (fecha, [(slug, imagen)])
     (D(2026,12,7),[("perfume-del-dia_corvus",PDD("corvus"))]),
     (D(2026,12,8),[("encuesta_cloud-o-mod",L.story_poll("¿Cloud o Mod?","VOTA Y TE RECOMENDAMOS","cloud","modvanilla","CLOUD","MOD"))]),
     (D(2026,12,9),[("aviso-carrusel_ariana",L.story_aviso(cov(2))),("perfume-del-dia_moonlight",PDD("moonlight"))]),
     (D(2026,12,10),[("tip_"+"donde-aplicar",L.story_tip(*TIPS["dondeaplicar"]))]),
     (D(2026,12,11),[("perfume-del-dia_cloud",PDD("cloud"))]),
     (D(2026,12,12),[("preguntas_para-quien-es-el-regalo",L.story_text("PREGÚNTANOS","¿Para quién es el regalo?","Cuéntanos y te recomendamos el perfume ideal."))]),
     (D(2026,12,13),[("resumen-semana",L.story_text("RESUMEN DE LA SEMANA","¿Qué perfume quieres ver la próxima semana?","Respóndenos con el sticker de preguntas.","GRACIAS POR ACOMPAÑARNOS"))]),
     (D(2026,12,14),[("perfume-del-dia_monaco",PDD("monaco"))]),
     (D(2026,12,15),[("encuesta_amber-oud-o-laventure",L.story_poll("¿Amber Oud o L'Aventure?","VOTA Y TE RECOMENDAMOS","aoedp","lavblanche","AMBER OUD","L'AVENTURE"))]),
     (D(2026,12,16),[("aviso-carrusel_amber-oud",L.story_aviso(cov(7))),("perfume-del-dia_dubai-night",PDD("dubainight"))]),
     (D(2026,12,17),[("tip_guardar",L.story_tip(*TIPS["guardar"]))]),
     (D(2026,12,18),[("perfume-del-dia_gold-edition",PDD("goldedition"))]),
     (D(2026,12,19),[("perfume-del-dia_laventure-rose",PDD("lavrose"))]),
     (D(2026,12,20),[("resena-cliente_plantilla",L.story_review())]),
     (D(2026,12,21),[("perfume-del-dia_lyra",PDD("lyra")),("ultimos-pedidos-navidad",L.story_text("REGALOS DE NAVIDAD","Pide tu regalo a tiempo","Escríbenos por WhatsApp y te asesoramos. (Añade con un sticker de texto tu fecha límite de envío.)"))]),
     (D(2026,12,22),[("encuesta_ya-tienes-tu-regalo",L.story_poll_text("¿Ya tienes tu regalo de Navidad?","VOTA"))]),
     (D(2026,12,23),[("aviso-carrusel_afnan",L.story_aviso(cov(12))),("perfume-del-dia_night-out",PDD("nightout"))]),
     (D(2026,12,24),[("mensaje_nochebuena",L.story_text("NOCHEBUENA","Feliz Nochebuena","De parte de L'Essence, gracias por ser parte de esta primera etapa. Que esta noche esté llena de buenos momentos.","L'ESSENCE  ·  PERFUMES ORIGINALES"))]),
     (D(2026,12,25),[("mensaje_navidad",L.story_text("NAVIDAD","Feliz Navidad","Gracias por confiar en nosotros. Que este día esté lleno de buenos momentos y buenos aromas.","L'ESSENCE  ·  PERFUMES ORIGINALES"))]),
     (D(2026,12,26),[("perfume-del-dia_thank-u-next-2",PDD("tun2"))]),
     (D(2026,12,27),[("tip_eau-de-parfum-vs-toilette",L.story_tip(*TIPS["edpedt"]))]),
     (D(2026,12,28),[("perfume-del-dia_ursa",PDD("ursa"))]),
     (D(2026,12,29),[("encuesta_dia-o-noche",L.story_poll("¿Perfume de día o de noche?","VOTA Y TE RECOMENDAMOS","dive","nightout","DE DÍA","DE NOCHE"))]),
     (D(2026,12,30),[("aviso-carrusel_club-de-nuit",L.story_aviso(cov(17))),("perfume-del-dia_club-de-nuit-iconic",PDD("iconic"))]),
     (D(2026,12,31),[("tip_como-saber-si-es-original",L.story_tip(*TIPS["original"])),("mensaje_fin-de-ano",L.story_text("FIN DE AÑO","Feliz cierre de año","Gracias por acompañarnos en este inicio. Nos vemos en 2027 con más fragancias.","L'ESSENCE  ·  PERFUMES ORIGINALES"))]),
     (D(2027,1,1),[("mensaje_ano-nuevo",L.story_text("AÑO NUEVO","Feliz Año Nuevo","Que 2027 venga con buenos aromas y mejores momentos.","L'ESSENCE  ·  PERFUMES ORIGINALES"))]),
     (D(2027,1,2),[("perfume-del-dia_animale-for-men",PDD("animmen"))]),
     (D(2027,1,3),[("resumen-del-mes",L.story_text("RESUMEN DEL MES","¿Qué quieres ver en enero?","Cuéntanos con el sticker de preguntas.","GRACIAS POR ACOMPAÑARNOS"))]),
     # semana 0 (pendientes)
     (D(2026,12,5),[("preguntas_para-quien-es-el-regalo",L.story_text("PREGÚNTANOS","¿Para quién es el regalo?","Cuéntanos y te recomendamos el perfume ideal."))]),
     (D(2026,12,6),[("resumen-semana",L.story_text("RESUMEN DE LA SEMANA","¿Qué perfumes quieres ver?","Respóndenos con el sticker de preguntas.","GRACIAS POR ACOMPAÑARNOS"))]),
    ]
    for fecha,items in S:
        for sl,im in items: st(fecha,sl,im)
    # ---- destacadas ----
    dest=os.path.join(OUT,"destacadas"); os.makedirs(dest+"/portadas",exist_ok=True)
    COV=[("ariana-grande","cloud"),("al-haramain","goldedition"),("afnan","nightout"),("ahli","swag"),("armaf","iconic"),("otras-marcas","monaco")]
    for nm,k in COV: save(L.cover_product(k),f"{dest}/portadas/portada-{nm}.jpg")
    save(L.cover_icon("gift"),f"{dest}/portadas/portada-navidad.jpg"); save(L.cover_icon("sparkle"),f"{dest}/portadas/portada-tips.jpg")
    BR={"Ariana Grande":"ariana-grande","Al Haramain":"al-haramain","Afnan":"afnan","Ahli":"ahli","Armaf":"armaf"}
    cnt={}
    for k,m,nm,pr,pg in [FD[x] for x in FD]:
        b=BR.get(m,"otras-marcas"); os.makedirs(f"{dest}/fichas/{b}",exist_ok=True)
        cnt[b]=cnt.get(b,0)+1
        save(L.story_ficha(k,label=m.upper()),f"{dest}/fichas/{b}/{cnt[b]:02d}_{slug(short(k))}.jpg")
    print("estaticos listos")
def build_reels():
    for pid,fecha,fmt,title,keys in pieces:
        if fmt!="Reel": continue
        folder=dayfolder(fecha,weekname(fecha)); out=os.path.join(folder,f"reel_{pid:02d}_{slug(title)[:40]}.mp4")
        if os.path.exists(out): continue
        spec=dict(REEL_SPECS[pid]); spec["items"]=keys
        tmp=out+".tmp.mp4"; tot=L.render_reel(spec,tmp); os.replace(tmp,out); print("reel",pid,round(tot,1),"s",flush=True)
if __name__=="__main__":
    what=sys.argv[1] if len(sys.argv)>1 else "estaticos"
    if what=="estaticos": build_static()
    elif what=="reels": build_reels()
