#!/usr/bin/env python3
"""SARHAD NEWS lower-thirds — reusable, matches official ticker v2 white diagonal.
1920x1080 transparent overlays. Sample placeholders only."""
import os,subprocess
from PIL import Image,ImageDraw,ImageFont
ROOT=os.path.expanduser('~/workspace/sarhad-news');OUT=os.path.join(ROOT,'lower-thirds')
W,H=1920,1080;RED=(204,12,33);BLACK=(40,42,43);WHITE=(253,253,253);GREY=(92,96,99);DARK=(23,25,26);AMBER=(150,105,0)
logo=Image.open(os.path.join(ROOT,'closing-world-update/sarhad-news-logo-transparent.png')).convert('RGBA')
studio=Image.open(os.path.join(ROOT,'virtual-studio-v7-orbital/sarhad-news-studio-orbital-background-no-presenter-16x9.jpg')).convert('RGB').resize((W,H))
def F(s,b=True):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if b else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
CASES={
 'presenter':('PRESENTER','SAMPLE NAME','Presenter  •  Sarhad News',BLACK),
 'reporter':('REPORTER','SAMPLE NAME','Reporter  •  Sarhad News',BLACK),
 'correspondent':('CORRESPONDENT','SAMPLE NAME','Correspondent  •  SAMPLE LOCATION',BLACK),
 'guest':('INTERVIEW','SAMPLE GUEST NAME','Guest  •  Sample organisation',BLACK),
 'expert':('EXPERT','SAMPLE EXPERT NAME','Expert  •  Sample field / institution',BLACK),
 'category':('NEWS CATEGORY','WORLD UPDATE','Sample category strap  •  Sarhad News',BLACK),
 'breaking':('BREAKING NEWS','SAMPLE BREAKING HEADLINE','Placeholder only — verified details to follow',RED),
 'developing':('DEVELOPING STORY','SAMPLE DEVELOPING HEADLINE','Placeholder only — details being verified',AMBER),
}
def lower(case,slide=1.0):
    tag,name,sub,accent=CASES[case]
    img=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(img,'RGBA')
    # elegant slide-in from left with ease; slide 0..1
    off=int(-900*(1-slide))
    x0,y0=90+off,742;bw,bh=1380,168
    # shadow
    d.rounded_rectangle([x0+8,y0+10,x0+bw+8,y0+bh+10],14,fill=(0,0,0,90))
    # white main panel
    d.rounded_rectangle([x0,y0,x0+bw,y0+bh],14,fill=(*WHITE,250))
    d.rectangle([x0,y0,x0+bw,y0+7],fill=(*accent,255))
    # logo panel left
    d.rounded_rectangle([x0+18,y0+24,x0+196,y0+bh-24],10,fill=(245,245,245,255),outline=(220,220,220,255),width=2)
    lg=logo.copy();lg.thumbnail((150,104));img.alpha_composite(lg,(int(x0+107-lg.width/2),int(y0+bh/2-lg.height/2)));d=ImageDraw.Draw(img,'RGBA')
    # diagonal red slash
    d.polygon([(x0+214,y0+bh),(x0+244,y0),(x0+264,y0),(x0+234,y0+bh)],fill=(*RED,255))
    # tag pill
    tf=F(25);tw=d.textbbox((0,0),tag,font=tf)[2]+40
    d.rounded_rectangle([x0+282,y0+24,x0+282+tw,y0+66],21,fill=(*accent,255))
    if case=='breaking':d.ellipse([x0+300,y0+38,x0+318,y0+56],fill=WHITE);d.text((x0+328,y0+33),tag,font=tf,fill=WHITE)
    else:d.text((x0+302,y0+33),tag,font=tf,fill=WHITE)
    # name + sub
    d.text((x0+284,y0+74),name,font=F(52),fill=DARK)
    d.text((x0+286,y0+132),sub,font=F(28,False),fill=GREY)
    return img
if __name__=='__main__':
    previews=[]
    for case in CASES:
        ov=lower(case);ov.save(os.path.join(OUT,f'lower-third-{case}-transparent.png'))
        prev=studio.convert('RGBA');prev.alpha_composite(ov);prev.convert('RGB').save(os.path.join(OUT,f'lower-third-{case}-preview.jpg'),quality=92)
        previews.append(prev.convert('RGB').resize((640,360)))
    sheet=Image.new('RGB',(1280,1440),(14,14,16))
    for i,im in enumerate(previews):sheet.paste(im,((i%2)*640,(i//2)*360))
    sheet.save(os.path.join(OUT,'lower-thirds-all.jpg'),quality=92)
    # animated preview: each slides in, holds, 2s each = 16s, 960x540
    frames=os.path.join(OUT,'frames');os.makedirs(frames,exist_ok=True);names=list(CASES);idx=0
    for case in names:
        for i in range(60):
            p=min(1,i/18);slide=1-(1-p)**3
            if i>48:slide=max(0,1-((i-48)/12)**2)
            fr=studio.convert('RGBA');fr.alpha_composite(lower(case,slide))
            fr.convert('RGB').resize((960,540)).save(os.path.join(frames,f'f{idx:04d}.jpg'),quality=88);idx+=1
    subprocess.run(['ffmpeg','-y','-v','error','-framerate','30','-i',os.path.join(frames,'f%04d.jpg'),'-c:v','libx264','-pix_fmt','yuv420p','-r','30',os.path.join(OUT,'lower-thirds-animated-preview.mp4')],check=True)
    print('8 lower thirds + animated preview saved')
