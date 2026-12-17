#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, deterministic)."""
from PIL import Image, ImageDraw, ImageFont
import pathlib
ROOT=pathlib.Path(__file__).resolve().parent.parent; A=ROOT/"assets"; A.mkdir(exist_ok=True)
BG="#04140a"; ACC="#4ade80"; CARD="#14532d"
def font(n,b=False):
 p="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if b else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
 return ImageFont.truetype(p,n)
def frame(step,total=12):
 im=Image.new("RGB",(1200,750),BG); d=ImageDraw.Draw(im,"RGBA")
 d.ellipse([760,-260,1320,300],fill=CARD+"cc"); d.rounded_rectangle([48,44,1152,706],28,fill=(255,255,255,18),outline=(255,255,255,60))
 d.text((84,74),"ARA 1186 - Loneliness Guide",font=font(46,True),fill="#f8fafc")
 d.text((84,136),"forest trail - local & private - EN / PT / ES",font=font(24),fill=ACC)
 vals=[('Indoor', 2), ('Outdoor', 2), ('Online', 2)]; mx=max(v for _,v in vals)
 for i,(lab,v) in enumerate(vals):
  y=220+i*78; w=int(620*v/mx*min(1,(step+1)/total))
  d.text((84,y),lab,font=font(22),fill="#e2e8f0"); d.rounded_rectangle([300,y,300+max(w,8),y+34],12,fill=ACC)
  d.text((320+max(w,8),y+2),str(v),font=font(22,True),fill="#f8fafc")
 for i,(lab,v) in enumerate([('Activities', '6'), ('Done', '2'), ('Minutes done', '50')]):
  x=84+i*340; d.rounded_rectangle([x,600,x+300,682],18,fill=(0,0,0,90))
  d.text((x+22,612),v,font=font(38,True),fill=ACC); d.text((x+22,656),lab,font=font(18),fill="#cbd5e1")
 return im
frame(11).save(A/"print.png")
frames=[frame(i) for i in range(12)]+[frame(11)]*4
frames[0].save(A/"demo.gif",save_all=True,append_images=frames[1:],duration=140,loop=0)
print("assets ok")
