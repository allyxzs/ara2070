#!/usr/bin/env python3
"""Generate logo.svg, print.png and demo.gif with PIL (deterministic)."""
import os
from PIL import Image, ImageDraw, ImageFont
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..")
ACC="#4ade80"; MOTIF="spectrum"; NAME="Transhumanism Futures Atlas"; ID="ara2070"; SCORE="57.5"
def rgb(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))
def font(s):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf","/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if os.path.exists(p): return ImageFont.truetype(p,s)
    return ImageFont.load_default()
def motif(d,x,y,w,h,phase=0):
    c=rgb(ACC)
    if MOTIF=="waves":
        for j in range(3):
            pts=[(x+i, y+h//2+int(28*((i/60+phase+j)%2-1))) for i in range(0,w,12)]
            d.line(pts,fill=c if j==0 else (200,210,235),width=4)
        d.rounded_rectangle([x,y+10,x+110,y+h-10],14,outline=c,width=4)
    elif MOTIF=="rings":
        cx,cy=x+w//2,y+h//2
        for r in (86,64,42): d.ellipse([cx-r,cy-r,cx+r,cy+r],outline=c,width=4)
        d.ellipse([cx-13,cy-13,cx+13,cy+13],fill=c); d.line([x,cy,cx-100,cy],fill=(220,228,245),width=3); d.line([cx+100,cy,x+w,cy],fill=(220,228,245),width=3)
    elif MOTIF=="podium":
        for i,hh in enumerate((80,125,60)):
            xx=x+40+i*(w//3); d.rounded_rectangle([xx,y+h-hh,xx+w//3-70,y+h],10,fill=tuple(v//2 for v in c),outline=c,width=3)
            d.ellipse([xx+w//6-38,y+h-hh-34,xx+w//6-14,y+h-hh-10],outline=c,width=4)
    elif MOTIF=="maze":
        d.line([x,y+h,x,y+20,x+w//2,y+20,x+w//2,y+h//2,x+70,y+h//2,x+70,y+h],fill=c,width=6)
        d.line([x+w//2,y+20,x+w-40,y+20,x+w-40,y+h-30,x+w//2+60,y+h-30],fill=c,width=6)
        d.ellipse([x-8,y+h-8,x+10,y+h+10],fill=(255,255,255)); d.ellipse([x+w//2+50,y+h-42,x+w//2+74,y+h-18],fill=c)
    elif MOTIF=="tree":
        cy=y+h//2; d.line([x,cy,x+130,cy],fill=(255,255,255),width=5)
        for dy in (-70,0,70):
            d.line([x+130,cy,x+300,cy+dy,x+w-40,cy+dy],fill=c,width=5); d.ellipse([x+w-58,cy+dy-13,x+w-32,cy+dy+13],fill=c)
        d.ellipse([x+118,cy-11,x+142,cy+13],fill=c)
    else:
        for i in range(w):
            t=i/w; col=(int(248*(1-t)+c[0]*t),int(180*(1-abs(t-.5)*2)+c[1]*t*.6),int(90*(1-t)+c[2]*t))
            d.line([x+i,y+h//2-17,x+i,y+h//2+17],fill=col,width=1)
        cx=x+int(w*.72); d.ellipse([cx-27,y+h//2-27,cx+27,y+h//2+27],fill=(11,18,32),outline=(255,255,255),width=4); d.ellipse([cx-10,y+h//2-10,cx+10,y+h//2+10],fill=c)
def frame(phase=0):
    im=Image.new("RGB",(1200,760),(7,11,20)); d=ImageDraw.Draw(im)
    d.ellipse([820,-260,1420,340],fill=tuple(v//4 for v in rgb(ACC)))
    d.rounded_rectangle([48,40,300,82],21,outline=rgb(ACC),width=2); d.text((68,50),ID+" · 127.0.0.1",font=font(22),fill=rgb(ACC))
    d.text((48,104),NAME,font=font(42),fill=(238,242,255))
    d.rounded_rectangle([48,180,1152,430],26,fill=(20,28,46),outline=(70,82,110),width=2)
    motif(d,90,205,1020,200,phase)
    for i in range(3):
        x=48+i*376; d.rounded_rectangle([x,462,x+352,690],24,fill=(18,25,42),outline=(64,76,104),width=2)
        d.rounded_rectangle([x+26,496,x+26+int(300*(0.45+0.16*((i+phase)%3))),524],14,fill=rgb(ACC))
        d.text((x+26,548),["Index "+SCORE,"EN · PT · ES","Local-first"][i],font=font(30),fill=(238,242,255))
        d.text((x+26,600),"127.0.0.1 only" if i==2 else "deterministic demo",font=font(21),fill=(160,172,200))
    return im
def main():
    out=os.path.join(ROOT,"assets"); os.makedirs(out,exist_ok=True)
    logo=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128"><rect width="128" height="128" rx="28" fill="#070b14"/><circle cx="64" cy="64" r="38" fill="none" stroke="{ACC}" stroke-width="7"/><circle cx="64" cy="64" r="13" fill="{ACC}"/><path d="M14 64h24M90 64h24" stroke="#fff" stroke-width="6" stroke-linecap="round"/></svg>\n'
    open(os.path.join(out,"logo.svg"),"w").write(logo)
    frame(0).save(os.path.join(out,"print.png"))
    frames=[frame(i%3) for i in range(12)]
    frames[0].save(os.path.join(out,"demo.gif"),save_all=True,append_images=frames[1:],duration=220,loop=0)
if __name__=="__main__": main()
