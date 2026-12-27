#!/usr/bin/env python3
"""Editable SARHAD NEWS social post templates.
Edit TEMPLATES text / replace photo placeholder with licensed image path in make(), rerun.
Placeholder content is SAMPLE only - never publish as real news/quote/statistic.
"""
from PIL import Image, ImageDraw, ImageFont
import os, textwrap
BASE=os.path.dirname(os.path.abspath(__file__))
LOGO=Image.open(os.path.expanduser('~/workspace/sarhad-news/sarhad-news-logo-official.png')).convert('RGB')
STUDIO=Image.open(os.path.expanduser('~/workspace/sarhad-news/virtual-studio-v7-orbital/sarhad-news-studio-orbital-wide-angle-16x9.jpg')).convert('RGB')
RED=(204,12,33);BLACK=(40,42,43);WHITE=(253,253,253);GREY=(92,96,99);NAVY=(11,31,58)
def F(sz,b=True):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if b else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',sz)
TEMPLATES=[
 ('01-breaking-news','BREAKING NEWS','SAMPLE HEADLINE','Replace with verified headline.','Date / Time: SAMPLE'),
 ('02-world-news','WORLD NEWS','SAMPLE HEADLINE','Short supporting text here. Category: World.','Source: SAMPLE SOURCE'),
 ('03-politics','POLITICS','SAMPLE HEADLINE','Country / Region: SAMPLE','Source: SAMPLE SOURCE'),
 ('04-business-economy','BUSINESS & ECONOMY','SAMPLE HEADLINE','Verified data area: — (source/date required)','Source: SAMPLE SOURCE'),
 ('05-technology-science','TECHNOLOGY & SCIENCE','SAMPLE HEADLINE','Short summary here. Evidence labelled.','Source: SAMPLE SOURCE'),
 ('06-sports','SPORTS','SAMPLE MATCH / EVENT','Verified score: —  Competition/Date/Teams required','Source: SAMPLE OFFICIAL SOURCE'),
 ('07-climate-environment','CLIMATE & ENVIRONMENT','SAMPLE HEADLINE','Location: SAMPLE  Date: SAMPLE','Source: SAMPLE SOURCE'),
 ('08-news-explainer','EXPLAINER','SAMPLE QUESTION?','1. Point one\n2. Point two\n3. Point three\n4. Point four','Sources: SAMPLE REFERENCES'),
 ('09-quote-card','QUOTE','“SAMPLE VERIFIED QUOTATION”','Speaker Name — Accurate Identification','Source / Date: SAMPLE'),
 ('10-news-update','UPDATE','SAMPLE REVISED HEADLINE','Brief update summary. Original: SAMPLE reference.','Updated: SAMPLE DATE / TIME'),
]
FORMATS=[('instagram-square',1080,1080),('instagram-vertical',1080,1350),('facebook',1200,630),('x',1600,900),('tiktok-vertical',1080,1920)]
def wrap(d,text,fnt,maxw):
    words=text.split();lines=[];cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if d.textlength(t,font=fnt)<=maxw:cur=t
        else:lines.append(cur);cur=w
    if cur:lines.append(cur)
    return lines
def make(slug,label,headline,sub,meta,fmt,w,h,photo=None):
    im=Image.new('RGB',(w,h),WHITE);d=ImageDraw.Draw(im)
    photo_h=int(h*0.46) if h>=w else int(h*0.52)
    # photo area (licensed placeholder: studio image, labelled)
    ph=(Image.open(photo).convert('RGB') if photo else STUDIO.copy())
    scale=max(w/ph.width,photo_h/ph.height);ph=ph.resize((int(ph.width*scale),int(ph.height*scale)))
    x=(ph.width-w)//2;y=(ph.height-photo_h)//2;im.paste(ph.crop((x,y,x+w,y+photo_h)),(0,0))
    d.rectangle([0,0,w,photo_h],outline=RED,width=4)
    d.rectangle([24,24,24+d.textlength('SAMPLE IMAGE PLACEHOLDER',font=F(max(20,w//45)))+28,24+max(44,h//22)],fill=BLACK)
    d.text((38,32),'SAMPLE IMAGE PLACEHOLDER',font=F(max(20,w//45)),fill=WHITE)
    # label bar
    ly=photo_h;d.rectangle([0,ly,w,ly+int(h*0.075)+18],fill=RED if 'BREAKING' in label or label=='UPDATE' else NAVY)
    d.text((int(w*0.05),ly+12),label,font=F(max(28,int(h*0.038))),fill=WHITE)
    # headline
    ty=ly+int(h*0.075)+42;maxw=int(w*0.90)
    hf=F(max(34,int(w*0.052)))
    for line in wrap(d,headline,hf,maxw)[:3]:
        d.text((int(w*0.05),ty),line,font=hf,fill=BLACK);ty+=int(w*0.062)
    d.rectangle([int(w*0.05),ty+8,int(w*0.05)+int(w*0.16),ty+18],fill=RED);ty+=38
    sf=F(max(24,int(w*0.030)),False)
    for para in sub.split('\n'):
        for line in wrap(d,para,sf,maxw)[:4]:
            d.text((int(w*0.05),ty),line,font=sf,fill=GREY);ty+=int(w*0.040)
    # footer logo + tagline + meta
    fh=max(92,int(h*0.11));fy=h-fh
    d.rectangle([0,fy,w,h],fill=BLACK)
    lg=LOGO.copy();lg.thumbnail((fh-16,fh-16));im.paste(lg,(int(w*0.04),fy+8))
    tx=int(w*0.04)+lg.width+24
    d.text((tx,fy+14),'SARHAD NEWS',font=F(max(24,int(fh*0.30))),fill=WHITE)
    d.text((tx,fy+14+int(fh*0.38)),'Facts First. The World Informed.',font=F(max(18,int(fh*0.20)),False),fill=(220,220,220))
    mf=F(max(18,int(w*0.022)),False)
    d.text((int(w*0.05),fy-int(h*0.045)-8),meta,font=mf,fill=GREY)
    out=os.path.join(BASE,fmt);os.makedirs(out,exist_ok=True)
    path=os.path.join(out,f'{slug}-{fmt}-{w}x{h}.png');im.save(path);return path
if __name__=='__main__':
    n=0
    for t in TEMPLATES:
        for fmt,w,h in FORMATS:
            print(make(*t,fmt,w,h));n+=1
    print('TOTAL',n)
