# 製作：EmilyDuet（YouTube）https://github.com/emilyduet/gemini-receipt-ledger　授權：CC BY-NC 4.0，分享請標示出處
"""第二關：10 張攤在桌上只拍一張；其中 3 張動手腳。標準答案在 truth_hard.csv（不會被覆蓋）。先跑 make_receipts.py。"""
import random
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
F='C:/Windows/Fonts/'
random.seed(7); np.random.seed(7)
W,H=2400,1500
bg=np.full((H,W,3),(118,92,68),float)+np.random.normal(0,7,(H,W,1)); bg=Image.fromarray(bg.clip(0,255).astype('uint8'))
def crop(no):
    im=Image.open(f'receipts/r{no}.jpg'); return im.crop((95,75,im.width-95,im.height-75))
def bad(shop,date,items,tot,pay):  # 收據自己加總就錯
    im=Image.new('RGB',(620,560),(250,248,242)); d=ImageDraw.Draw(im); f=lambda s:ImageFont.truetype(F+'msjh.ttc',s); ink=(35,35,35)
    d.text((310,34),shop,font=f(46),fill=ink,anchor='ma'); d.text((40,108),'日期 '+date,font=f(27),fill=ink); y=180
    d.line((40,y,580,y),fill=ink,width=2); y+=16
    for a,b in items+[('合計',f'${tot}'),('付款',pay)]:
        d.text((40,y),a,font=f(30),fill=ink); d.text((580,y),str(b),font=f(30),fill=ink,anchor='ra'); y+=52
    d.text((310,516),'DEMO 示範收據・店家為虛構',font=f(20),fill=ink,anchor='ma'); return im
pic=[crop(f'{i:02d}') for i in range(1,8)]
pic.append(bad('山腳早餐店','2026/12/18 07:20',[('蛋餅',45),('豆漿',30),('飯糰',50)],135,'現金'))   # 正確加總 125

pic.append(crop('03'))
pic.append(crop('10'))
for i,im in enumerate(pic):
    im.thumbnail((430,640)); im=im.convert('RGBA').rotate(random.uniform(-9,9)+(180 if i==1 else 0),expand=True,resample=3)
    bg.paste(im,(25+(i%5)*472+random.randint(-6,6),35+(i//5)*730+random.randint(-10,25)),im)
bg.filter(ImageFilter.GaussianBlur(1)).save('receipts/hard_one_photo.jpg',quality=82)
