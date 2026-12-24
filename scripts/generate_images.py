#!/usr/bin/env python3
"""Render Shopora portfolio boards with Pillow from the same design tokens as prototype/style.css.
No headless browser was available in the build environment, so boards are drawn programmatically
to mirror the HTML prototype. All visuals are original shapes/gradients; no stock imagery."""
from PIL import Image, ImageDraw, ImageFont
import os
OUT=os.path.join(os.path.dirname(__file__),"..","images"); os.makedirs(OUT,exist_ok=True)
NAVY=(11,31,58); GOLD=(201,162,39); INK=(34,22,43); PLUM=(109,31,60); PLUM2=(138,42,78)
IVORY=(251,247,242); BLUSH=(243,226,216); SAGE=(157,178,154); MUTED=(122,110,126); LINE=(234,223,216); WHITE=(255,255,255)
S="/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf"; SER="/usr/share/fonts/truetype/liberation/LiberationSerif-%s.ttf"
def f(sz,bold=False,serif=False): return ImageFont.truetype((SER if serif else S)%("Bold" if bold else "Regular"),sz)
def rr(d,box,r,fill=None,outline=None,w=1): d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=w)
def txt(d,xy,s,font,fill=INK,anchor="la"): d.text(xy,s,font=font,fill=fill,anchor=anchor)
def grad(img,box,c1,c2):
    x0,y0,x1,y1=box; h=max(1,y1-y0)
    for i in range(h):
        t=i/h; c=tuple(int(c1[j]+(c2[j]-c1[j])*t) for j in range(3))
        ImageDraw.Draw(img).line([(x0,y0+i),(x1,y0+i)],fill=c)
def dress(d,cx,top,w,h,fill=(255,255,255)):
    pts=[(cx-w*.13,top),(cx+w*.13,top),(cx+w*.07,top+h*.30),(cx+w*.38,top+h),(cx-w*.38,top+h),(cx-w*.07,top+h*.30)]
    d.polygon(pts,fill=fill)
def thumb(img,d,box,c1,c2,label=None):
    x0,y0,x1,y1=box
    m=Image.new("L",(x1-x0,y1-y0),0); ImageDraw.Draw(m).rounded_rectangle([0,0,x1-x0-1,y1-y0-1],radius=18,fill=255)
    g=Image.new("RGB",(x1-x0,y1-y0)); grad(g,[0,0,x1-x0,y1-y0],c1,c2)
    gd=ImageDraw.Draw(g); dress(gd,(x1-x0)//2,int((y1-y0)*.16),int((x1-x0)*.62),int((y1-y0)*.84),(255,252,248))
    img.paste(g,(x0,y0),m)
    if label: rr(d,[x0+10,y0+10,x0+10+d.textlength(label,font=f(17,True))+22,y0+42],16,WHITE); txt(d,(x0+21,y0+15),label,f(17,True),PLUM)
PRODS=[("Ivory Dress","$49","$69",(243,226,216),(217,166,121)),("Terracotta Tote","$38","$52",(232,176,138),(180,85,45)),
("Sage Dress","$44","",(220,232,218),(157,178,154)),("Plum Dress","$72","$95",(201,138,166),PLUM)]
def chip(d,x,y,s,on=False):
    w=d.textlength(s,font=f(19,True))+30; rr(d,[x,y,x+w,y+38],19,INK if on else WHITE,LINE); txt(d,(x+w/2,y+8),s,f(19,True),WHITE if on else INK,"ma"); return x+w+10
def btn(d,box,s,fill=PLUM,fg=WHITE,sz=20):
    rr(d,box,14,fill); txt(d,((box[0]+box[2])/2,(box[1]+box[3])/2),s,f(sz,True),fg,"mm")
def tabbar(d,x,y,w,on=0):
    d.line([(x,y),(x+w,y)],fill=LINE,width=2)
    for i,lb in enumerate(["Home","Shop","Saved","Profile"]):
        cx=x+w*(i+.5)/4; c=PLUM if i==on else MUTED
        if i==on: d.ellipse([cx-4,y+12,cx+4,y+20],fill=PLUM)
        txt(d,(cx,y+30),lb,f(17,True),c,"ma")
def card(img,d,x,y,w,p,btnlabel=False):
    thumb(img,d,[x,y,x+w,y+118],p[3],p[4]); txt(d,(x,y+126),p[0],f(19,True)); txt(d,(x,y+152),"Rating 4.8 - Demo",f(16),MUTED)
    txt(d,(x,y+176),p[1],f(20,True))
    if p[2]: txt(d,(x+d.textlength(p[1],font=f(20,True))+8,y+178),p[2],f(17),MUTED)
    if btnlabel: btn(d,[x,y+206,x+w,y+248],"Add to bag",sz=17)

def phone(img,x,y,w,h,kind):
    d=ImageDraw.Draw(img); rr(d,[x,y,x+w,y+h],46,(14,11,22)); rr(d,[x+9,y+9,x+w-9,y+h-9],38,IVORY)
    rr(d,[x+w/2-52,y+9,x+w/2+52,y+32],11,(14,11,22)); cx=x+28; cw=w-56; cy=y+52
    if kind=="home":
        txt(d,(cx,cy),"shopora",f(27,True,True)); txt(d,(cx+d.textlength("shopora",font=f(27,True,True)),cy),".",f(27,True,True),GOLD)
        txt(d,(x+w-28,cy+2),"Search  Saved  Bag",f(21),INK,"ra"); cy+=46
        txt(d,(cx,cy),"Good morning, Ayesha",f(18),MUTED); cy+=28
        txt(d,(cx,cy),"Find a look",f(36,True,True)); txt(d,(cx,cy+42),"you'll love.",f(36,True,True),PLUM); cy+=98
        rr(d,[cx,cy,cx+cw,cy+50],14,WHITE,LINE); txt(d,(cx+16,cy+13),"Search dresses, shoes, bags...",f(18),MUTED); cy+=66
        xx=cx
        for i,s in enumerate(["All","Dresses","Shoes"]): xx=chip(d,xx,cy,s,i==0)
        cy+=56; grad(img,[cx,cy,cx+cw,cy+138],PLUM,PLUM2); d=ImageDraw.Draw(img)
        txt(d,(cx+20,cy+16),"NEW SEASON",f(16,True),(240,201,214)); txt(d,(cx+20,cy+42),"The Autumn Edit",f(28,True,True),WHITE)
        txt(d,(cx+20,cy+80),"Up to 30% off demo picks",f(17),WHITE); btn(d,[cx+20,cy+106,cx+128,cy+140],"Shop now",WHITE,PLUM,17)
        dress(d,cx+cw-58,cy+16,80,122,(255,240,245)); cy+=156
        txt(d,(cx,cy),"Trending now",f(21,True)); txt(d,(cx+cw,cy),"See all",f(17,True),PLUM,"ra"); cy+=36
        card(img,d,cx,cy,(cw-16)//2,PRODS[0]); card(img,d,cx+(cw+16)//2,cy,(cw-16)//2,PRODS[1])
        tabbar(d,cx,y+h-92,cw,0)
    elif kind=="listing":
        txt(d,(cx,cy),"←",f(26,True)); txt(d,(x+w/2,cy),"Dresses",f(24,True),INK,"ma"); txt(d,(cx+cw,cy+2),"Filter",f(18,True),INK,"ra"); cy+=42
        txt(d,(cx,cy),"128 demo products",f(17),MUTED); cy+=34; xx=cx
        for i,s in enumerate(["All sizes","S","M","L"]): xx=chip(d,xx,cy,s,i==0)
        cy+=58
        for i in range(4):
            px=cx+(i%2)*((cw+16)//2); py=cy+(i//2)*272; card(img,d,px,py,(cw-16)//2,PRODS[i],True)
        tabbar(d,cx,y+h-92,cw,1)
    elif kind=="detail":
        thumb(img,d,[cx,cy,cx+cw,cy+300],PRODS[0][3],PRODS[0][4]); d=ImageDraw.Draw(img)
        for px,s in [(cx+14,"<"),(cx+cw-52,"S")]: d.ellipse([px,cy+14,px+38,cy+52],fill=WHITE); txt(d,(px+19,cy+20),s,f(20,True),INK,"ma")
        txt(d,(x+w/2,cy+268),"● ○ ○",f(16),PLUM,"ma"); cy+=322
        txt(d,(cx,cy),"Ivory Wrap Dress",f(25,True)); txt(d,(cx+cw,cy),"$49",f(26,True),INK,"ra"); cy+=36
        txt(d,(cx,cy),"Rating 4.8 - 212 reviews - Demo",f(17),MUTED); txt(d,(cx+cw,cy),"$69",f(17),MUTED,"ra"); cy+=34
        txt(d,(cx,cy),"Soft drape, adjustable waist tie and",f(18),MUTED); txt(d,(cx,cy+25),"a midi hem. Concept product copy.",f(18),MUTED); cy+=66
        txt(d,(cx,cy),"Size",f(19,True)); cy+=32; xx=cx
        for i,s in enumerate(["XS","S","M","L","XL"]): xx=chip(d,xx,cy,s,i==2)
        cy+=58; txt(d,(cx,cy),"Colour",f(19,True)); cy+=34
        for i,c in enumerate([(246,235,221),SAGE,PLUM,(217,184,124)]):
            px=cx+i*56; d.ellipse([px,cy,px+40,cy+40],fill=c,outline=PLUM if i==0 else LINE,width=3 if i==0 else 1)
        cy+=66; btn(d,[cx,cy,cx+108,cy+54],"Save",WHITE,INK); d.rounded_rectangle([cx,cy,cx+108,cy+54],radius=14,outline=LINE,width=2)
        btn(d,[cx+122,cy,cx+cw,cy+54],"Add to bag · $49"); cy+=72
        txt(d,(x+w/2,cy),"Free demo returns within 30 days",f(16),MUTED,"ma")
    elif kind=="cart":
        txt(d,(cx,cy),"←",f(26,True)); txt(d,(x+w/2,cy),"Your bag (2)",f(24,True),INK,"ma"); cy+=48
        txt(d,(x+w/2,cy),"Bag  —  Delivery  —  Pay",f(18,True),PLUM,"ma"); cy+=44
        for p,sub in [(PRODS[0],"Size M · Ivory"),(PRODS[1],"One size")]:
            rr(d,[cx,cy,cx+cw,cy+118],16,WHITE,LINE); thumb(img,d,[cx+10,cy+10,cx+82,cy+108],p[3],p[4]); d=ImageDraw.Draw(img)
            txt(d,(cx+98,cy+14),p[0],f(19,True)); txt(d,(cx+98,cy+42),sub,f(16),MUTED)
            txt(d,(cx+cw-14,cy+14),p[1],f(20,True),INK,"ra")
            for j,s in enumerate(["−","1","+"]):
                px=cx+98+j*42; rr(d,[px,cy+72,px+34,cy+104],8,WHITE,LINE); txt(d,(px+17,cy+77),s,f(18,True),INK,"ma")
            cy+=134
        txt(d,(cx,cy),"Promo code",f(18,True)); cy+=30; rr(d,[cx,cy,cx+cw,cy+50],12,WHITE,LINE); txt(d,(cx+16,cy+13),"Try DEMO10",f(18),MUTED); cy+=74
        for lb,v in [("Subtotal","$87.00"),("Delivery","Free")]:
            txt(d,(cx,cy),lb,f(19),MUTED); txt(d,(cx+cw,cy),v,f(19,True),INK,"ra"); cy+=34
        d.line([(cx,cy),(cx+cw,cy)],fill=LINE,width=2); cy+=14
        txt(d,(cx,cy),"Total",f(22,True)); txt(d,(cx+cw,cy),"$87.00",f(22,True),INK,"ra"); cy+=48
        btn(d,[cx,cy,cx+cw,cy+58],"Checkout securely →",sz=21); cy+=76
        txt(d,(x+w/2,cy),"Demo checkout — no real payment",f(16),MUTED,"ma")
    elif kind=="profile":
        d.ellipse([cx,cy,cx+64,cy+64],fill=PLUM); txt(d,(cx+32,cy+14),"A",f(32,True,True),WHITE,"ma")
        txt(d,(cx+80,cy+6),"Ayesha Khan",f(23,True)); txt(d,(cx+80,cy+38),"Demo account · Gold member",f(16),MUTED)
        txt(d,(cx+cw,cy+8),"",f(24),INK,"ra"); cy+=90
        rr(d,[cx,cy,cx+cw,cy+84],16,WHITE,LINE)
        for i,(v,lb) in enumerate([("12","Orders"),("840","Points"),("18","Saved")]):
            px=cx+cw*(i+.5)/3; txt(d,(px,cy+12),v,f(26,True),INK,"ma"); txt(d,(px,cy+48),lb,f(16),MUTED,"ma")
        cy+=112; txt(d,(cx,cy),"My orders",f(21,True)); cy+=38
        for oid,sub,tag in [("Order #DEMO-1042","Arriving Thu · 2 items","On its way"),("Order #DEMO-1031","Delivered · 1 item","Delivered")]:
            rr(d,[cx,cy,cx+cw,cy+76],14,WHITE,LINE); txt(d,(cx+16,cy+12),oid,f(19,True)); txt(d,(cx+16,cy+42),sub,f(16),MUTED)
            tw=d.textlength(tag,font=f(15,True))+24; rr(d,[cx+cw-tw-12,cy+14,cx+cw-12,cy+46],16,(246,223,232)); txt(d,(cx+cw-tw/2-12,cy+20),tag,f(15,True),PLUM,"ma"); cy+=92
        cy+=8
        for s in ["Wishlist","Addresses","Payment methods","Notifications","Help & support"]:
            txt(d,(cx,cy),s,f(19)); txt(d,(cx+cw,cy),"›",f(22),MUTED,"ra"); cy+=34; d.line([(cx,cy),(cx+cw,cy)],fill=LINE,width=1); cy+=18
        tabbar(d,cx,y+h-92,cw,3)

def save(img,name): img.save(os.path.join(OUT,name),optimize=True); print(name,img.size)

# COVER 1600x1200 navy/gold
img=Image.new("RGB",(1600,1200),NAVY); d=ImageDraw.Draw(img)
for i in range(1200): d.line([(0,i),(1600,i)],fill=(11,31,58+int(i/40)))
d=ImageDraw.Draw(img); d.ellipse([1050,-320,1750,380],outline=(201,162,39),width=2); d.ellipse([1150,-220,1650,280],outline=(90,110,150),width=1)
txt(d,(90,80),"SAAD SOLUTIONS  ·  SAMPLE / CONCEPT PROJECT",f(24,True),GOLD)
txt(d,(90,150),"Shopora",f(118,True,True),WHITE); txt(d,(94,292),"Fashion E-Commerce",f(52,True,True),(240,201,214))
txt(d,(94,362),"UI/UX Design",f(52,True,True),WHITE)
rr(d,[94,452,190,460],4,GOLD)
for i,s in enumerate(["Mobile app screens + responsive web homepage","Design system · user flows · developer handoff","Fictional brand — demo products & prices"]):
    txt(d,(94,496+i*42),"-  "+s,f(26), (216,207,224))
rr(d,[94,660,700,756],18,(255,255,255)); txt(d,(124,682),"UI UX Design for Websites & Mobile Apps",f(27,True),NAVY)
txt(d,(124,718),"Guru service portfolio sample",f(21),MUTED)
txt(d,(94,1080),"Designed by Saad Solutions",f(26,True),WHITE); txt(d,(94,1120),"guru.com/freelancers/saad-solutions",f(22),(170,185,210))
phone(img,1120,150,380,880,"home")
save(img,"cover.png")

# MOBILE BOARD
img=Image.new("RGB",(2100,1180),(23,19,33)); d=ImageDraw.Draw(img)
txt(d,(70,46),"Shopora — Mobile App Screens",f(48,True,True),WHITE); txt(d,(70,110),"Concept design by Saad Solutions · fictional brand, demo data",f(24),(216,207,224))
kinds=["home","listing","detail","cart","profile"]; labels=["01 Home","02 Listing","03 Product Detail","04 Cart / Checkout","05 Profile"]
for i,k in enumerate(kinds):
    x=60+i*408; phone(img,x,170,372,860,k); d=ImageDraw.Draw(img); txt(d,(x+186,1060),labels[i],f(24,True),(216,207,224),"ma")
save(img,"mobile-screens.png")

# WEB SCREEN
img=Image.new("RGB",(1800,1250),(23,19,33)); d=ImageDraw.Draw(img)
txt(d,(70,44),"Shopora — Web Homepage",f(46,True,True),WHITE); txt(d,(70,104),"Responsive concept storefront · Saad Solutions",f(24),(216,207,224))
rr(d,[70,160,1730,1190],24,IVORY); rr(d,[70,160,1730,222],24,(237,230,242)); d.rectangle([70,198,1730,222],fill=(237,230,242))
for i in range(3): d.ellipse([100+i*34,182,120+i*34,202],fill=(201,191,214))
rr(d,[240,176,1560,208],9,WHITE); txt(d,(900,183),"shopora.example — concept demo",f(18),MUTED,"ma")
txt(d,(120,248),"shopora",f(36,True,True)); txt(d,(120+d.textlength("shopora",font=f(36,True,True)),248),".",f(36,True,True),GOLD)
txt(d,(900,258),"New In    Women    Shoes    Bags    Sale",f(23),INK,"ma"); txt(d,(1680,252),"Search   Saved   Bag (2)",f(23),INK,"ra")
txt(d,(120,350),"NEW SEASON · DEMO COLLECTION",f(20,True),PLUM)
txt(d,(120,392),"Wear the story",f(74,True,True)); txt(d,(120,478),"you want to tell.",f(74,True,True),PLUM)
txt(d,(120,590),"Concept fashion storefront designed for clarity,",f(25),MUTED); txt(d,(120,628),"warmth and fast checkout — on every screen size.",f(25),MUTED)
btn(d,[120,690,330,752],"Shop the edit",sz=23); btn(d,[350,690,590,752],"Explore lookbook",WHITE,INK,23)
d.rounded_rectangle([350,690,590,752],radius=14,outline=LINE,width=2)
txt(d,(120,792),"4.8 demo rating     Free demo returns     Secure checkout",f(20),MUTED)
thumb(img,d,[980,330,1680,850],PRODS[0][3],PRODS[0][4]); d=ImageDraw.Draw(img)
rr(d,[1020,730,1420,826],16,WHITE); txt(d,(1046,748),"Ivory Wrap Dress",f(24,True)); txt(d,(1046,786),"Rating 4.8 - $49 (was $69) - Demo",f(20),MUTED)
txt(d,(120,900),"Trending now",f(34,True,True)); txt(d,(1680,908),"View all →",f(21,True),PLUM,"ra")
for i,p in enumerate(PRODS): card(img,d,120+i*405,952,372,p)
save(img,"web-screen.png")

# STYLE GUIDE
img=Image.new("RGB",(1800,1400),IVORY); d=ImageDraw.Draw(img)
txt(d,(70,50),"Shopora — Style Guide & Design System",f(46,True,True)); txt(d,(70,112),"Design tokens used across mobile + web concept screens",f(24),MUTED)
txt(d,(70,176),"COLOURS",f(22,True),PLUM)
cols=[("Plum Primary","#6D1F3C",PLUM),("Plum Light","#8A2A4E",PLUM2),("Gold Accent","#C9A227",GOLD),("Ink","#22162B",INK),("Ivory BG","#FBF7F2",IVORY),("Blush","#F3E2D8",BLUSH),("Sage","#9DB29A",SAGE),("Muted Text","#7A6E7E",MUTED)]
for i,(n,hx,c) in enumerate(cols):
    x=70+(i%4)*425; y=220+(i//4)*190; rr(d,[x,y,x+385,y+110],18,c,LINE,2); txt(d,(x,y+124),n,f(22,True)); txt(d,(x,y+152),hx,f(20),MUTED)
txt(d,(70,620),"TYPOGRAPHY",f(22,True),PLUM)
txt(d,(70,660),"Display / Serif 48 — Wear the story",f(44,True,True)); txt(d,(70,730),"Heading 28 — Trending now",f(30,True))
txt(d,(70,780),"Body 16 — Soft drape, adjustable waist tie and a midi hem.",f(22)); txt(d,(70,820),"Caption 13 — Free demo returns within 30 days",f(18),MUTED)
txt(d,(980,620),"SPACING · 4pt scale",f(22,True),PLUM)
for i,v in enumerate([4,8,12,16,24,32,48]):
    y=668+i*34; rr(d,[980,y,980+v*4,y+20],5,GOLD); txt(d,(980+v*4+14,y-2),f"{v}px",f(19),MUTED)
txt(d,(70,900),"COMPONENTS",f(22,True),PLUM)
btn(d,[70,950,330,1014],"Primary button",sz=22); btn(d,[355,950,615,1014],"Secondary",WHITE,INK,22); d.rounded_rectangle([355,950,615,1014],radius=14,outline=LINE,width=2)
rr(d,[640,950,1010,1014],14,WHITE,LINE,2); txt(d,(664,968),"Search products...",f(21),MUTED)
xx=70
for i,s in enumerate(["All","Dresses","Shoes","Sale"]): xx=chip(d,xx,1046,s,i==0)
card(img,d,70,1120,300,PRODS[0])
rr(d,[430,1120,1010,1330],18,WHITE,LINE,2); txt(d,(462,1146),"Order card",f(24,True)); txt(d,(462,1188),"Order #DEMO-1042 · Arriving Thu",f(21),MUTED)
rr(d,[462,1236,640,1282],23,(246,223,232)); txt(d,(551,1246),"On its way",f(19,True),PLUM,"ma")
txt(d,(1080,900),"RADIUS & ELEVATION",f(22,True),PLUM)
for i,(r,lb) in enumerate([(8,"Inputs 8"),(14,"Buttons 14"),(18,"Cards 18"),(24,"Hero 24")]):
    y=950+i*96; rr(d,[1080,y,1260,y+72],r,WHITE,LINE,2); txt(d,(1290,y+22),lb,f(21))
txt(d,(1080,1340),"Contrast: plum on ivory & white on plum pass WCAG AA for large/UI text.",f(18),MUTED)
save(img,"style-guide.png")

# USER FLOW
img=Image.new("RGB",(1800,1150),IVORY); d=ImageDraw.Draw(img)
txt(d,(70,50),"Shopora — User Flow",f(48,True,True)); txt(d,(70,116),"Primary shopping journey + account flow (concept)",f(25),MUTED)
def flowbox(x,y,title,sub,c=PLUM):
    rr(d,[x,y,x+250,y+150],20,WHITE,LINE,2); rr(d,[x,y,x+250,y+14],7,c)
    txt(d,(x+125,y+42),title,f(25,True),INK,"ma")
    for i,s in enumerate(sub): txt(d,(x+125,y+84+i*28),s,f(18),MUTED,"ma")
def arrow(x,y): txt(d,(x,y),"→",f(44,True),GOLD,"mm")
txt(d,(70,200),"SHOPPING FLOW",f(22,True),PLUM)
steps=[("Browse",["Home · categories","search & filters"]),("Product",["Gallery · size/colour","reviews"]),("Cart",["Quantity · promo","totals"]),("Checkout",["Delivery · payment","review"]),("Confirmation",["Order number","tracking"])]
for i,(t,s) in enumerate(steps):
    x=70+i*338; flowbox(x,250,t,s,PLUM if i<4 else (63,107,58))
    if i<4: arrow(x+292,325)
txt(d,(70,480),"Key decisions: guest checkout allowed · size guide on product page · promo field never blocks checkout · clear order tracking after purchase.",f(21),MUTED)
txt(d,(70,560),"ACCOUNT FLOW",f(22,True),PLUM)
steps2=[("Sign in",["Email / social","demo account"]),("Profile",["Orders · points","saved items"]),("Orders",["Status · tracking","returns"]),("Wishlist",["Saved products","move to bag"]),("Settings",["Addresses · payment","notifications"])]
for i,(t,s) in enumerate(steps2):
    x=70+i*338; flowbox(x,610,t,s,NAVY)
    if i<4: arrow(x+292,685)
rr(d,[70,840,1730,1050],20,NAVY); txt(d,(110,872),"Design principles",f(30,True,True),WHITE)
for i,s in enumerate(["1. One clear primary action per screen","2. Prices, delivery & returns visible before checkout","3. Large tap targets (≥44px) and readable type at every size"]):
    txt(d,(110,922+i*38),s,f(23),(216,207,224))
txt(d,(1730,1096),"Shopora concept · Saad Solutions",f(20),MUTED,"ra")
save(img,"user-flow.png")
print("done")
