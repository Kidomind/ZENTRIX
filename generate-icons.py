from pathlib import Path
from PIL import Image
root=Path('android/app/src/main/res')
im=Image.open('icon.png').convert('RGB')
for density,size in [('mdpi',48),('hdpi',72),('xhdpi',96),('xxhdpi',144),('xxxhdpi',192)]:
    d=root/('mipmap-'+density); d.mkdir(parents=True,exist_ok=True)
    for name in ('ic_launcher','ic_launcher_round'):
        im.resize((size,size),Image.Resampling.LANCZOS).save(d/(name+'.png'))
for d in root.glob('mipmap-anydpi*'):
    for name in ('ic_launcher.xml','ic_launcher_round.xml'):
        (d/name).unlink(missing_ok=True)
