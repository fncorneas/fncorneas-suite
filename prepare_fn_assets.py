from PIL import Image, ImageChops
from pathlib import Path
src=Path(r'C:\Users\LENOVO\AppData\Local\hermes\cache\documents\files')
out=Path(r'C:\Users\LENOVO\Documents\FnCorneas-assets')
out.mkdir(exist_ok=True)
files={
 'fncorneas':'pear-fly-yellow.jpg',
 'discord':'tea-team-watch.jpg',
 'exness':'rest-shop-pear.png',
 'finotive':'leaf-eye-front.png',
 'telegram':'fast-pair-work.jpg',
 'whatsapp':'moon-world-back.jpg',
 'mexc':'step-fast-week.png',
 'wmt':'wind-time-cake.png',
 'hfm':'fine-face-pear.jpg',
 'tiktok':'egg-scale-orange.jpg',
 'x':'boot-heat-lake.jpg',
}
for name,filename in files.items():
 im=Image.open(src/filename).convert('RGB')
 # Crop to square, preserving the subject/logo with a little breathing room.
 w,h=im.size
 side=min(w,h)
 im=im.crop(((w-side)//2,(h-side)//2,(w+side)//2,(h+side)//2))
 # Black logo images benefit from using a tight non-black bound, then fitting with margin.
 if name in {'discord','exness','finotive','telegram','whatsapp','mexc','hfm','tiktok','x'}:
  px=im.load(); xs=[];ys=[]
  for y in range(0,side,3):
   for x in range(0,side,3):
    r,g,b=px[x,y]
    if name=='mexc': active=max(r,g,b)>45
    elif name=='telegram': active=(b>80 and g>70)
    elif name=='whatsapp': active=(g>75 and g>r*1.25)
    elif name=='hfm': active=max(r,g,b)>55
    elif name=='tiktok': active=max(r,g,b)>45
    elif name=='x': active=max(r,g,b)>65
    elif name=='finotive': active=(g>65 or b>70) and (g>r*1.15 or b>r*1.2)
    else: active=max(r,g,b)>70
    if active: xs.append(x);ys.append(y)
  if xs and ys:
   pad=int(side*.08)
   box=(max(0,min(xs)-pad),max(0,min(ys)-pad),min(side,max(xs)+pad+1),min(side,max(ys)+pad+1))
   cropped=im.crop(box)
  else: cropped=im
 else: cropped=im
 # For icon sources create a padded image for the round crop; initials and avatar use full square art.
 canvas=Image.new('RGB',(400,400),(10,13,23))
 if name=='fncorneas':
  crop=cropped.resize((400,400),Image.Resampling.LANCZOS)
 else:
  # make small logo centered with intentional clear margin, especially for MEXC / WhatsApp
  ratio=.66 if name in {'mexc','whatsapp'} else .78
  thumb=cropped.copy(); thumb.thumbnail((int(400*ratio),int(400*ratio)),Image.Resampling.LANCZOS)
  x=(400-thumb.width)//2;y=(400-thumb.height)//2
  canvas.paste(thumb,(x,y));crop=canvas
 crop.save(out/(name+'.png'),optimize=True)
print('Created',len(files),'square icon files in',out)
