#!/usr/bin/env python3
"""SARHAD NEWS official ticker — reusable template.
Usage: python3 make_ticker.py [variant] [headline] [location] [datetime]
Variants: standard | breaking | world | developing
Outputs transparent 1920x1080 overlay PNG. Colours: Sarhad Black #282A2B, Red #CC0C21, White #FDFDFD.
Typography intent: Archivo labels, Inter ticker, IBM Plex Mono time (DejaVu fallback)."""
import os,sys,subprocess
from PIL import Image,ImageDraw,ImageFont
ROOT=os.path.expanduser('~/workspace/sarhad-news');OUT=os.path.join(ROOT,'ticker-v2')
W,H=1920,1080;RED=(204,12,33);BLACK=(40,42,43);WHITE=(253,253,253);GREY=(92,96,99);DARK=(23,25,26)
logo=Image.open(os.path.join(ROOT,'closing-world-update/sarhad-news-logo-transparent.png')).convert('RGBA')
studio=Image.open(os.path.join(ROOT,'virtual-studio-v7-orbital/sarhad-news-studio-orbital-background-no-presenter-16x9.jpg')).convert('RGB').resize((W,H))
def F(s,b=True):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if b else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
def M(s):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',s)
VARIANTS={
 'standard':dict(label='SARHAD NEWS',label_bg=BLACK,accent=RED,headline='EXAMPLE HEADLINE — Placeholder text for ticker design only  •  EXAMPLE — Second placeholder headline scrolls here  •  EXAMPLE — Replace with verified headlines before broadcast',loc='EXAMPLE LOCATION'),
 'breaking':dict(label='BREAKING NEWS',label_bg=RED,accent=RED,headline='EXAMPLE BREAKING HEADLINE — Placeholder only, not live news  •  EXAMPLE — Verified details will appear here during a real bulletin',loc='EXAMPLE LOCATION'),
 'world':dict(label='WORLD UPDATE',label_bg=BLACK,accent=RED,headline='EXAMPLE WORLD HEADLINE — Placeholder text for design only  •  EXAMPLE — International placeholder story two  •  EXAMPLE — International placeholder story three',loc='WORLD'),
 'developing':dict(label='DEVELOPING STORY',label_bg=(120,84,0),accent=(212,160,32),headline='EXAMPLE DEVELOPING HEADLINE — Placeholder only, details being verified  •  EXAMPLE — Updates will follow when confirmed',loc='EXAMPLE LOCATION'),
}
def ticker(variant,headline=None,loc=None,dt='00:00  •  01 JAN 2026',scroll=0):
    v=VARIANTS[variant];headline=headline or v['headline'];loc=loc or v['loc']
    img=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(img,'RGBA')
    # safe margin guide area: ticker inside 48px sides, bottom 54px
    x0,x1=48,W-48;bar_y,bar_h=H-54-92,92
    # location + datetime strip above bar (right)
    d.rounded_rectangle([x1-760,bar_y-52,x1,bar_y-8],10,fill=(*DARK,235))
    d.ellipse([x1-738,bar_y-40,x1-720,bar_y-22],fill=(*RED,255))
    d.text((x1-710,bar_y-44),loc,font=F(25),fill=WHITE)
    tw=d.textbbox((0,0),dt,font=M(24))[2];d.text((x1-22-tw,bar_y-43),dt,font=M(24),fill=(220,224,228))
    # main bar
    d.rounded_rectangle([x0,bar_y,x1,bar_y+bar_h],12,fill=(253,253,253,250))
    d.rectangle([x0,bar_y,x1,bar_y+6],fill=(*v['accent'],255))
    # logo white panel (approved logo rule)
    d.rounded_rectangle([x0+10,bar_y+12,x0+196,bar_y+bar_h-12],8,fill=(*WHITE,255))
    lg=logo.copy();lg.thumbnail((150,66));img.alpha_composite(lg,(int(x0+103-lg.width/2),bar_y+13));d=ImageDraw.Draw(img,'RGBA')
    # label
    label=v['label'];lf=F(30);lw=d.textbbox((0,0),label,font=lf)[2]+44
    d.rounded_rectangle([x0+206,bar_y+14,x0+206+lw,bar_y+bar_h-14],8,fill=(*v['label_bg'],255))
    if variant=='breaking':
        d.ellipse([x0+224,bar_y+36,x0+244,bar_y+56],fill=WHITE)
        d.text((x0+254,bar_y+30),label,font=lf,fill=WHITE)
    else:
        d.text((x0+228,bar_y+30),label,font=lf,fill=WHITE)
    d.polygon([(x0+206+lw+6,bar_y+bar_h),(x0+206+lw+34,bar_y),(x0+206+lw+52,bar_y),(x0+206+lw+24,bar_y+bar_h)],fill=(*RED,255))
    # scrolling headline area (clipped)
    hx=x0+272+lw;hw=x1-hx-24
    layer=Image.new('RGBA',(hw,bar_h),(0,0,0,0));ld=ImageDraw.Draw(layer)
    hf=F(34,False);text=headline+'   •   '
    twd=ld.textbbox((0,0),text,font=hf)[2];off=-(scroll%max(1,twd))
    for rep in range(3):ld.text((off+rep*twd,26),text,font=hf,fill=(23,25,26))
    img.alpha_composite(layer,(hx,bar_y))
    # fade edges of scroll area
    fade=Image.new('RGBA',(70,bar_h),(0,0,0,0))
    for i in range(70):
        a=int(248*(1-i/70));ImageDraw.Draw(fade).line([i,0,i,bar_h],fill=(253,253,253,a))
    img.alpha_composite(fade,(hx,bar_y))
    fade2=fade.transpose(Image.FLIP_LEFT_RIGHT);img.alpha_composite(fade2,(x1-94,bar_y))
    return img
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1] in VARIANTS:
        v=sys.argv[1];hl=sys.argv[2] if len(sys.argv)>2 else None
        ticker(v,hl).save(os.path.join(OUT,f'ticker-{v}-transparent.png'));print(v,'saved')
    else:
        previews=[]
        for v in VARIANTS:
            ov=ticker(v);ov.save(os.path.join(OUT,f'ticker-{v}-transparent.png'))
            prev=studio.convert('RGBA');prev.alpha_composite(ov);prev.convert('RGB').save(os.path.join(OUT,f'ticker-{v}-preview.jpg'),quality=92)
            previews.append(prev.convert('RGB').resize((960,540)))
        sheet=Image.new('RGB',(1920,1080),(14,14,16))
        for i,im in enumerate(previews):sheet.paste(im,((i%2)*960,(i//2)*540))
        sheet.save(os.path.join(OUT,'ticker-all-variants.jpg'),quality=92)
        # animated scrolling preview: 12s, 3s per variant, 960x540
        frames=os.path.join(OUT,'frames');os.makedirs(frames,exist_ok=True);names=list(VARIANTS)
        for i in range(360):
            v=names[i//90];ov=ticker(v,scroll=int((i%90)*7))
            fr=studio.convert('RGBA');fr.alpha_composite(ov);fr.convert('RGB').resize((960,540)).save(os.path.join(frames,f'f{i:04d}.jpg'),quality=88)
        subprocess.run(['ffmpeg','-y','-v','error','-framerate','30','-i',os.path.join(frames,'f%04d.jpg'),'-c:v','libx264','-pix_fmt','yuv420p','-r','30',os.path.join(OUT,'ticker-animated-preview.mp4')],check=True)
        print('all variants + animated preview saved')
