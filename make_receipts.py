# 製作：EmilyDuet（YouTube）https://github.com/emilyduet/gemini-receipt-ledger　授權：CC BY-NC 4.0，分享請標示出處
"""產生 10 張虛構示範收據（photo-like）（標準答案在 truth.csv，不會被覆蓋）。需要 Pillow、numpy 和微軟正黑體／標楷體。"""
import csv, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='C:/Windows/Fonts/'
# 編號, 難題, 日期印法, 標準日期, 店名, 品項[(名,金額)], 折扣, 幣別, 付款, 特效, 額外行
R=[
('01','基本款','2026/12/01 08:12','2026-12-01','晨光便利店',[('鮮奶茶',45),('御飯糰',35),('茶葉蛋',13)],0,'TWD','悠遊卡','',[]),
('02','民國年','115年12月03日','2026-12-03','大樹文具行',[('A4 影印紙',129),('藍筆 x3',45),('資料夾',60)],0,'TWD','現金','',[]),
('03','有折扣','2026/12/05 19:40','2026-12-05','小島超市',[('雞胸肉',189),('高麗菜',69),('洗碗精',99)],50,'TWD','信用卡','',[]),
('04','收現與找零','2026/12/06 12:31','2026-12-06','阿福麵店',[('牛肉麵',180),('燙青菜',50),('滷味',85)],0,'TWD','現金','',[('收現',1000),('找零',685)]),
('05','褪色模糊','2026/12/08 15:06','2026-12-08','河邊咖啡',[('拿鐵',130),('可頌',85)],0,'TWD','行動支付','fade',[]),
('06','歪斜陰影','2026/12/10 21:17','2026-12-10','北辰藥局',[('口罩',99),('維他命C',368),('OK繃',58)],0,'TWD','信用卡','tilt',[]),
('07','手寫大寫數字','115.12.12','2026-12-12','永信五金',[('燈泡',240),('延長線',398)],0,'TWD','現金','hand',[]),
('08','有退貨','2026/12/14 17:55','2026-12-14','青田書店',[('食譜',380),('筆記本',120),('退貨 筆記本',-120)],0,'TWD','信用卡','',[]),
('09','日圓收據','2026/12/16 10:22','2026-12-16','さくら商店',[('おにぎり',160),('お茶',150),('カレー',498)],0,'JPY','信用卡','',[]),
('10','日期被撕掉','','無法辨識','綠野花坊',[('百合花束',650),('緞帶',30)],0,'TWD','現金','torn',[]),
]
def big(n):
    d='零壹貳參肆伍陸柒捌玖'; a,b,c=n//100,n//10%10,n%10
    return f'{d[a]}佰{d[b]}拾{d[c]}元整'
rows=[]
for no,trap,dp,dt,shop,items,disc,cur,pay,fx,extra in R:
    random.seed(int(no)); np.random.seed(int(no))
    hand=fx=='hand'; jp=cur=='JPY'
    fn=F+('kaiu.ttf' if hand else ('YuGothM.ttc' if jp else 'msjh.ttc'))
    f=lambda s:ImageFont.truetype(fn,s)
    W=620; H=560+50*(len(items)+len(extra)+(1 if disc else 0))
    im=Image.new('RGB',(W,H),(250,248,242)); d=ImageDraw.Draw(im)
    ink=(188,184,178) if fx=='fade' else ((30,50,130) if hand else (35,35,35))
    y=34; d.text((W/2,y),shop,font=f(46),fill=ink,anchor='ma'); y+=74
    if dp: d.text((40,y),('日付 ' if jp else '日期 ')+dp,font=f(27),fill=ink)
    y+=44; d.text((40,y),'No. '+f'{random.randint(10000,99999)}',font=f(24),fill=ink); y+=44
    d.line((40,y,W-40,y),fill=ink,width=2); y+=16
    def line(a,b,s=29):
        global y; d.text((40,y),a,font=f(s),fill=ink); d.text((W-40,y),b,font=f(s),fill=ink,anchor='ra'); y+=50
    for n,p in items: line(n,f'{p:,}')
    if disc: line('會員折扣',f'-{disc}')
    d.line((40,y,W-40,y),fill=ink,width=2); y+=16
    tot=sum(p for _,p in items)-disc
    line('合計',('¥' if jp else '$')+f'{tot:,}' if not hand else big(tot),36); y+=8
    for a,b in extra: line(a,f'{b:,}')
    line('お支払い' if jp else '付款',{'信用卡':'クレジット'}.get(pay,pay) if jp else pay)
    d.text((W/2,H-44),'DEMO 示範收據・店家為虛構',font=ImageFont.truetype(F+'msjh.ttc',20),fill=ink,anchor='ma')
    if fx=='torn':
        # 撕掉日期那一角
        pts=[(0,96)]+[(x,150+random.randint(-9,9)) for x in range(0,430,24)]+[(430,96)]
        d.polygon(pts,fill=(118,92,68))
    a=np.asarray(im).astype(float); a+=np.random.normal(0,5,a.shape)
    im=Image.fromarray(a.clip(0,255).astype('uint8'))
    BW,BH=900,H+240; bg=np.full((BH,BW,3),(118,92,68),float)+np.random.normal(0,7,(BH,BW,1))
    bg=Image.fromarray(bg.clip(0,255).astype('uint8'))
    ang=-13 if fx=='tilt' else random.uniform(-3,3)
    m=Image.new('L',im.size,255).rotate(ang,expand=True,resample=3); rr=im.rotate(ang,expand=True,resample=3)
    bg.paste(rr,((BW-rr.width)//2,(BH-rr.height)//2),m)
    if fx=='tilt':
        g=np.clip(np.linspace(1.15,.38,BW),.38,1)[None,:,None]; bg=Image.fromarray((np.asarray(bg)*g).astype('uint8'))
    bg=bg.filter(ImageFilter.GaussianBlur(2.2 if fx=='fade' else .8))
    bg.save(f'receipts/r{no}.jpg',quality=88)
    rows.append([no,dt,shop,tot,cur,pay,trap])
S=[Image.open(f'receipts/r{r[0]}.jpg') for r in R]; sh=Image.new('RGB',(5*360,2*400),'#222')
for i,s in enumerate(S):
    s.thumbnail((350,390)); sh.paste(s,((i%5)*360+5,(i//5)*400+5))
sh.save('screenshots/00_receipts.jpg',quality=90)
