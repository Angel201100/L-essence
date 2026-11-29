import datetime as dt

# ---------- datos: las primeras 50 fragancias únicas (orden del catálogo) ----------
F=[ # key, marca, nombre, precio, pag
("dive","Afnan","Afnan 9 AM Dive",250000,1),("pf9am","Afnan","Afnan 9 AM Pour Femme",240000,1),
("elixir","Afnan","Afnan 9 PM Elixir",300000,1),("nightout","Afnan","Afnan 9 PM Night Out",360000,1),
("pf9pm","Afnan","Afnan 9 PM Pour Femme EDP",260000,1),("edp9pm","Afnan","Afnan 9PM Eau de Parfum",240000,1),
("rebel","Afnan","Afnan 9PM Rebel Eau de Parfum",320000,1),
("corvus","Ahli","Ahli Corvus Eau de Parfum",450000,1),("gemini","Ahli","Ahli Gemini",410000,1),
("karpos","Ahli","Ahli Karpos",450000,1),("lyra","Ahli","Ahli Lyra",440000,1),
("octans","Ahli","Ahli Octans Eau de Parfum",440000,1),("pegasus","Ahli","Ahli Pegasus",440000,2),
("swag","Ahli","Ahli Swag",450000,2),("ursa","Ahli","Ahli Ursa",450000,2),("vega","Ahli","Ahli Vega Eau de Parfum",450000,2),
("aquadubai","Al Haramain","Al Haramain Amber Oud Aqua Dubai",430000,2),
("dubainight","Al Haramain","Al Haramain Amber Oud Dubai Night",370000,2),
("aoedp","Al Haramain","Al Haramain Amber Oud Eau de Parfum",410000,2),
("goldedition","Al Haramain","Al Haramain Amber Oud Gold Edition",340000,2),
("goldext","Al Haramain","Al Haramain Amber Oud Gold Edition Extreme",420000,2),
("rouge","Al Haramain","Al Haramain Amber Oud Rouge",440000,2),
("lav","Al Haramain","Al Haramain L'Aventure",240000,2),
("lavblanche","Al Haramain","Al Haramain L'Aventure Blanche",240000,3),
("lavfemme","Al Haramain","Al Haramain L'Aventure Femme",240000,3),
("lavrose","Al Haramain","Al Haramain L'Aventure Rose",250000,3),
("animfem","Animale","Animale Animale Pour Femme",210000,3),("animmen","Animale","Animale For Men",160000,3),
("germany","Another Lab","Another Lab Germany 92",400000,3),("italy","Another Lab","Another Lab Italy 86",400000,3),
("monaco","Another Lab","Another Lab Monaco 11",400000,3),("rioh","Another Lab","Another Lab Rioh 22",400000,3),
("banderas","Antonio Banderas","Antonio Banderas Blue Seduction Eau de Toilette",180000,3),
("cloud2","Ariana Grande","Ariana Grande Cloud 2.0 Intense Eau de Parfum",410000,3),
("cloud","Ariana Grande","Ariana Grande Cloud Eau de Parfum",340000,3),
("cloudpink","Ariana Grande","Ariana Grande Cloud Pink Eau de Parfum",360000,4),
("modblush","Ariana Grande","Ariana Grande Mod Blush Eau de Parfum",340000,4),
("modvanilla","Ariana Grande","Ariana Grande Mod Vanilla Eau de Parfum",360000,4),
("moonlight","Ariana Grande","Ariana Grande Moonlight",270000,4),
("cherry","Ariana Grande","Ariana Grande R.E.M. Cherry Eclipse",360000,4),
("rem","Ariana Grande","Ariana Grande R.E.M. Eau de Parfum",320000,4),
("candy","Ariana Grande","Ariana Grande Sweet Like Candy Eau de Parfum",320000,4),
("tun2","Ariana Grande","Ariana Grande Thank U, Next 2.0 Eau de Parfum",330000,4),
("tun","Ariana Grande","Ariana Grande Thank U, Next Eau de Parfum",320000,4),
("beach","Armaf","Armaf Beach Party",240000,4),("bling","Armaf","Armaf Club de Nuit Bling",270000,4),
("iconic","Armaf","Armaf Club de Nuit Iconic",290000,4),("imperiale","Armaf","Armaf Club De Nuit Imperiale",250000,5),
("intedp","Armaf","Armaf Club de Nuit Intense Man Eau de Parfum",380000,5),
("intedt","Armaf","Armaf Club De Nuit Intense Man EDT",220000,5),
]
assert len(F)==50 and len({f[0] for f in F})==50
FD={f[0]:f for f in F}
def money(k): return "${:,.0f}".format(FD[k][3]).replace(",",".")
def short(k):
    n=FD[k][2]
    for p in ("Afnan ","Ahli ","Al Haramain ","Ariana Grande ","Armaf "): 
        if n.startswith(p): return n[len(p):]
    return n
# ---------- piezas de feed (Lote 1) ----------
D=dt.date
pieces=[ # id, fecha, formato, titulo, claves
(1,D(2026,12,7),"Reel","Colección Ahli · Parte 1 de 3",["corvus","gemini","karpos"]),
(2,D(2026,12,9),"Carrusel","Elige tu Ariana Grande",["cloud2","cloudpink","modblush","moonlight"]),
(3,D(2026,12,11),"Foto individual","Ariana Grande Cloud",["cloud"]),
(4,D(2026,12,12),"Reel","Ariana Grande: R.E.M., Cherry Eclipse y Sweet Like Candy",["cherry","rem","candy"]),
(5,D(2026,12,13),"Foto individual","Ariana Grande Mod Vanilla",["modvanilla"]),
(6,D(2026,12,14),"Reel","Another Lab: cuatro frascos, cuatro destinos",["germany","italy","monaco","rioh"]),
(7,D(2026,12,16),"Carrusel","Amber Oud de Al Haramain",["aquadubai","dubainight","aoedp","goldext","rouge"]),
(8,D(2026,12,18),"Foto individual","Amber Oud Gold Edition",["goldedition"]),
(9,D(2026,12,19),"Reel","L'Aventure de Al Haramain: 4 versiones",["lav","lavblanche","lavfemme","lavrose"]),
(10,D(2026,12,20),"Foto individual","Armaf Beach Party",["beach"]),
(11,D(2026,12,21),"Reel","Colección Ahli · Parte 2 de 3",["lyra","octans","pegasus"]),
(12,D(2026,12,23),"Carrusel","Afnan: del día a la noche (9 AM y 9 PM)",["dive","pf9am","nightout","rebel"]),
(13,D(2026,12,25),"Foto individual","Feliz Navidad + Afnan 9 PM Elixir",["elixir"]),
(14,D(2026,12,26),"Reel","Thank U, Next vs Thank U, Next 2.0",["tun","tun2"]),
(15,D(2026,12,27),"Foto individual","Afnan 9PM Eau de Parfum",["edp9pm"]),
(16,D(2026,12,28),"Reel","Colección Ahli · Parte 3 de 3",["swag","ursa","vega"]),
(17,D(2026,12,30),"Carrusel","Armaf Club de Nuit",["bling","iconic","imperiale","intedt"]),
(18,D(2027,1,1),"Foto individual","Feliz año + Armaf Club de Nuit Intense Man EDP",["intedp"]),
(19,D(2027,1,2),"Reel","3 clásicos desde $160.000",["animmen","animfem","banderas"]),
(20,D(2027,1,3),"Foto individual","Afnan 9 PM Pour Femme EDP",["pf9pm"]),
]
used=[k for p in pieces for k in p[4]]
assert sorted(used)==sorted(FD.keys()), set(FD)^set(used)
PBYKEY={k:p for p in pieces for k in p[4]}
# ---------- captions ----------
END="\n\n📍 Medellín · Envíos a toda Colombia\n💬 Escríbenos por WhatsApp y te ayudamos a elegir."
base="#perfumesoriginales #perfumesmedellin #perfumescolombia #fragancias"
tags={"Afnan":"#afnan #afnan9pm #perfumesarabes","Ahli":"#ahli #perfumesdecolección","Al Haramain":"#alharamain #amberoud #perfumesarabes",
 "Ariana Grande":"#arianagrande #arianagrandeperfume #perfumesparaella","Armaf":"#armaf #clubdenuit #perfumesarabes",
 "Another Lab":"#anotherlab","Animale":"#animale #perfumesclasicos","Antonio Banderas":"#antoniobanderas #perfumesclasicos"}
def lst(keys,emoji): return "\n".join(f"{emoji} {short(k)} · {money(k)}" for k in keys)
C={}
C[1]="Colección Ahli · Parte 1 de 3 ✨\n\nPrimera entrega de nuestra serie Ahli:\n"+lst(["corvus","gemini","karpos"],"🖤")+"\n\nSigue la serie para ver las partes 2 y 3 👀"
C[2]="Elige tu Ariana Grande 💭\n\nUn carrusel, cuatro fragancias:\n"+lst(["cloud2","cloudpink","modblush","moonlight"],"☁️")+"\n\n¿Cuál es tu favorita? Cuéntanos en los comentarios 👇"
C[3]="Ariana Grande Cloud Eau de Parfum ☁️\n"+money("cloud")+"\n\n100% original. Un regalo que siempre se agradece 🎁"
C[4]="Tres Ariana Grande, tres opciones 🍒\n\n"+lst(["cherry","rem","candy"],"✨")+"\n\n¿Con cuál te quedas? Te leemos 👇"
C[5]="Ariana Grande Mod Vanilla Eau de Parfum 🤍\n"+money("modvanilla")+"\n\n100% original. Escríbenos y te lo enviamos."
C[6]="Another Lab: cuatro frascos, cuatro destinos 🌍\n\n"+lst(["germany","italy","monaco","rioh"],"✨")+"\n\n¿Cuál te llama más la atención? 👇"
C[7]="Amber Oud de Al Haramain, la línea 🖤\n\nCinco versiones para elegir:\n"+lst(["aquadubai","dubainight","aoedp","goldext","rouge"],"✨")+"\n\nLa Gold Edition tiene su propia publicación el viernes 👀"
C[8]="Al Haramain Amber Oud Gold Edition ✨\n"+money("goldedition")+"\n\n100% original. Un clásico de la línea Amber Oud."
C[9]="L'Aventure de Al Haramain: cuatro versiones 🖤\n\n"+lst(["lav","lavblanche","lavfemme","lavrose"],"✨")+"\n\n¿Cuál es tu favorita? 👇"
C[10]="Armaf Beach Party 🌴\n"+money("beach")+"\n\n100% original. Colorido en el frasco y en el nombre."
C[11]="Colección Ahli · Parte 2 de 3 ✨\n\n"+lst(["lyra","octans","pegasus"],"🖤")+"\n\nMañana, más. Guarda el Reel 👀"
C[12]="Del día a la noche con Afnan 🌅🌙\n\n"+lst(["dive","pf9am","nightout","rebel"],"✨")+"\n\nGuarda esta publicación para tu lista de regalos 🎁"
C[13]="Feliz Navidad de parte de L'Essence 🎄🖤\n\nGracias por acompañarnos en esta primera etapa. Hoy te dejamos Afnan 9 PM Elixir · "+money("elixir")+"."
C[14]="Thank U, Next vs Thank U, Next 2.0 💜\n\n"+lst(["tun","tun2"],"✨")+"\n\n¿Cuál prefieres? Vota en los comentarios 👇"
C[15]="Afnan 9PM Eau de Parfum 🌙\n"+money("edp9pm")+"\n\n100% original. Para quien siempre sale de noche."
C[16]="Colección Ahli · Parte 3 de 3 ✨\n\n"+lst(["swag","ursa","vega"],"🖤")+"\n\n¿Cuál fue tu favorita de toda la serie? 👇"
C[17]="Armaf Club de Nuit 🖤\n\n"+lst(["bling","iconic","imperiale","intedt"],"✨")+"\n\nGuarda esta publicación para estrenar perfume en 2027 🥂"
C[18]="Feliz año nuevo 🥂 Gracias por estar aquí.\n\nPara empezar 2027: Armaf Club de Nuit Intense Man Eau de Parfum · "+money("intedp")+"."
C[19]="3 clásicos desde $160.000 🖤\n\n"+lst(["animmen","animfem","banderas"],"✨")+"\n\n¿Cuál ya tuviste? Cuéntanos 👇"
C[20]="Afnan 9 PM Pour Femme EDP 🌙\n"+money("pf9pm")+"\n\n100% original. Escríbenos y te ayudamos a elegir."
def tagline(keys):
    ms=[]; [ms.append(FD[k][1]) for k in keys if FD[k][1] not in ms]
    return base+" "+" ".join(tags[m] for m in ms)
