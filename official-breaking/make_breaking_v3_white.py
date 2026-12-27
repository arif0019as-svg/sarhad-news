#!/usr/bin/env python3
"""SARHAD NEWS BREAKING NEWS graphics package — reusable, editable placeholders only.
No fabricated news. 1920x1080. Official logo/colours, ticker v2 white diagonal language."""
import math,os,random,subprocess,textwrap
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
ROOT=os.path.expanduser('~/workspace/sarhad-news');OUT=os.path.join(ROOT,'breaking-package-v3-news-white')
W,H=1920,1080;RED=(204,12,33);BLACK=(40,42,43);WHITE=(253,253,253);GREY=(92,96,99);DARK=(18,19,21);AMBER=(150,105,0)
logo=Image.open(os.path.join(ROOT,'closing-world-update/sarhad-news-logo-transparent.png')).convert('RGBA')
def F(s,b=True):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if b else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
def M(s):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',s)
random.seed(11);stars=[(random.random()*W,random.random()*H,random.uniform(.6,2)) for _ in range(220)]
pts=[]
for lat_i in range(-80,81,5):
    lat=math.radians(lat_i);n=max(8,int(54*math.cos(lat)))
    for k in range(n):pts.append((lat,k/n*6.283))
def bg(t=0,accent=RED):
    arr=np.zeros((H,W,3),dtype=np.float32)
    for y in range(H):
        u=y/H;arr[y,:,:]=np.array([168,8,26.])+(np.array([92,4,16.])-np.array([168,8,26.]))*u
    img=Image.fromarray(arr.astype(np.uint8)).convert('RGBA');d=ImageDraw.Draw(img,'RGBA')
    for x,y,s in stars:d.ellipse([x-s,y-s,x+s,y+s],fill=(255,255,255,55))
    # restrained dotted globe right side, slow rotate
    cx,cy,R=1420,430,360;rot=t*.25
    d.ellipse([cx-R,cy-R,cx+R,cy+R],fill=(140,10,24,220),outline=(255,255,255,170),width=3)
    for lat,lon0 in pts:
        lon=lon0+rot;x3=math.cos(lat)*math.sin(lon);y3=math.sin(lat);z3=math.cos(lat)*math.cos(lon)
        if z3<0:continue
        x,y=cx+x3*R,cy-y3*R;s=1.7+2.6*z3
        col=accent if (int(lat*10)+int(lon0*10))%17==0 else (225,228,232)
        d.ellipse([x-s,y-s,x+s,y+s],fill=(*col,int(100+140*z3)))
    for k,(rx,ry,ang,col) in enumerate([(R*1.32,R*.38,-.28,accent),(R*1.5,R*.48,.2,WHITE)]):
        pp=[]
        for ai in range(0,361,4):
            a=math.radians(ai)+t*(.4 if k==0 else -.3);px,py=math.cos(a)*rx,math.sin(a)*ry
            pp.append((cx+px*math.cos(ang)-py*math.sin(ang),cy+px*math.sin(ang)+py*math.cos(ang)))
        d.line(pp+[pp[0]],fill=(*col,175),width=4)
    # diagonal red accent lines left
    for i in range(3):
        x=-120+i*54+int(18*math.sin(t+i));d.polygon([(x,H),(x+300,0),(x+330,0),(x+30,H)],fill=(*accent,34 if i else 70))
    return img
def header(img,label,accent,dt='00:00 • 01 JAN 2026',loc='SAMPLE LOCATION'):
    d=ImageDraw.Draw(img,'RGBA')
    # logo white panel top-left
    d.rounded_rectangle([70,58,430,178],14,fill=(*WHITE,255))
    lg=logo.copy();lg.thumbnail((150,96));img.alpha_composite(lg,(92,int(118-lg.height/2)));d=ImageDraw.Draw(img,'RGBA')
    d.text((252,88),'SARHAD',font=F(38),fill=DARK);d.text((252,128),'NEWS',font=F(38),fill=(0,0,0))
    # label pill
    lf=F(40);tw=d.textbbox((0,0),label,font=lf)[2]+96
    d.rounded_rectangle([70,214,70+tw,292],39,fill=(*accent,255))
    d.ellipse([96,240,122,266],fill=WHITE);d.text((136,230),label,font=lf,fill=WHITE)
    # date/time + location top-right
    d.rounded_rectangle([W-820,66,W-70,138],12,fill=(18,19,21,225))
    d.ellipse([W-792,92,W-772,112],fill=(*RED,255));d.text((W-760,86),loc,font=F(27),fill=WHITE)
    tw2=d.textbbox((0,0),dt,font=M(27))[2];d.text((W-92-tw2,86),dt,font=M(27),fill=(220,224,228))
    return img
def footer(img,source='Source: SAMPLE SOURCE — replace with verified attribution'):
    d=ImageDraw.Draw(img,'RGBA')
    # source attribution + ticker strip bottom
    d.rounded_rectangle([70,H-190,W-70,H-132],10,fill=(18,19,21,225))
    d.rectangle([70,H-190,84,H-132],fill=(*RED,255))
    d.text((104,H-176),source,font=F(29,False),fill=WHITE)
    d.rounded_rectangle([70,H-116,W-70,H-48],10,fill=(*WHITE,250))
    d.rectangle([70,H-116,W-70,H-108],fill=(*RED,255))
    d.text((100,H-98),'SARHAD NEWS  •  FACTS FIRST. THE WORLD INFORMED.',font=F(30),fill=DARK)
    tw=d.textbbox((0,0),'EXAMPLE TICKER PLACEHOLDER',font=F(26))[2]
    d.text((W-100-tw,H-96),'EXAMPLE TICKER PLACEHOLDER',font=F(26),fill=GREY)
    return img
def wrap(d,text,font,maxw):
    words=text.split();lines=[];cur=''
    for w in words:
        trial=(cur+' '+w).strip()
        if d.textbbox((0,0),trial,font=font)[2]<=maxw:cur=trial
        else:lines.append(cur);cur=w
    if cur:lines.append(cur)
    return lines
def layout(kind,t=0):
    conf={
     'background':('BREAKING NEWS',RED,'',''),
     'breaking-headline':('BREAKING NEWS',RED,'SAMPLE BREAKING HEADLINE','Placeholder sub-headline — replace with verified details only. No figures until confirmed.'),
     'developing':('DEVELOPING STORY',AMBER,'SAMPLE DEVELOPING HEADLINE','Placeholder — details are being verified. Updates will follow when confirmed.'),
     'live-update':('LIVE UPDATE',RED,'SAMPLE LIVE UPDATE HEADLINE','Placeholder live update — replace with verified information from the scene.'),
     'reporter-location':('LIVE',RED,'SAMPLE REPORTER NAME','Correspondent  •  SAMPLE LOCATION'),
    }[kind]
    label,accent,headline,sub=conf
    img=bg(t,accent);img=header(img,label,accent);d=ImageDraw.Draw(img,'RGBA')
    if headline:
        # editable headline panel
        d.rounded_rectangle([70,360,1240,700],16,fill=(*WHITE,250))
        d.rectangle([70,360,1240,372],fill=(*accent,255))
        d.polygon([(1240,700),(1310,360),(1340,360),(1270,700)],fill=(*RED,255))
        y=404
        for line in wrap(d,headline,F(76),1080):
            d.text((112,y),line,font=F(76),fill=DARK);y+=88
        y+=12
        for line in wrap(d,sub,F(34,False),1060):
            d.text((114,y),line,font=F(34,False),fill=GREY);y+=44
        if kind=='reporter-location':
            # map-pin style location chip
            d.rounded_rectangle([112,y+16,640,y+84],34,fill=(*BLACK,255))
            d.ellipse([140,y+36,166,y+62],fill=(*RED,255))
            d.text((182,y+32),'SAMPLE LOCATION',font=F(30),fill=WHITE)
    else:
        d.text((70,430),'BREAKING',font=F(150),fill=WHITE)
        d.text((70,580),'NEWS',font=F(150),fill=(255,255,255))
        d.text((74,760),'Editable background — add verified headline layout',font=F(34,False),fill=(225,228,232))
    img=footer(img)
    return img.convert('RGB')
KINDS=['background','breaking-headline','developing','live-update','reporter-location']
if __name__=='__main__':
    previews=[]
    for k in KINDS:
        im=layout(k);im.save(os.path.join(OUT,f'breaking-{k}.jpg'),quality=94)
        im.save(os.path.join(OUT,f'breaking-{k}.png'))
        previews.append(im.resize((640,360)))
    sheet=Image.new('RGB',(1280,1080),(14,14,16))
    for i,im in enumerate(previews):sheet.paste(im,((i%2)*640,(i//2)*360))
    sheet.save(os.path.join(OUT,'breaking-package-all.jpg'),quality=92)
    # restrained motion preview: 10s, 2s each, globe rotates
    frames=os.path.join(OUT,'frames');os.makedirs(frames,exist_ok=True);idx=0
    for k in KINDS:
        for i in range(60):
            layout(k,t=i/30).resize((960,540)).save(os.path.join(frames,f'f{idx:04d}.jpg'),quality=88);idx+=1
    subprocess.run(['ffmpeg','-y','-v','error','-framerate','30','-i',os.path.join(frames,'f%04d.jpg'),'-c:v','libx264','-pix_fmt','yuv420p','-r','30',os.path.join(OUT,'breaking-package-animated-preview.mp4')],check=True)
    print('breaking package saved')
