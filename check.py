# 製作：EmilyDuet（YouTube）https://github.com/emilyduet/gemini-receipt-ledger　授權：CC BY-NC 4.0，分享請標示出處
"""對分：python check.py            （檢查 results/ 全部）
      python check.py 我的結果.csv --hard   （跟第二關標準答案比，不加 --hard 就跟第一關比）
用店名對列，第二關的重複收據只算一次。單號另外算分：讀錯和「沒讀出來」分開列。"""
import csv,sys,glob
C='日期 店名 實付金額 幣別 付款方式'.split()
def rd(p):
    d={}
    for r in csv.DictReader(open(p,encoding='utf-8-sig')): d.setdefault(r['店名'].strip(),r)
    return d
a=[x for x in sys.argv[1:] if x!='--hard']; fs=a or sorted(glob.glob('results/*.csv'))
for p in fs:
    T=rd('truth_hard.csv' if '--hard' in sys.argv or 'onephoto' in p else 'truth.csv'); G=rd(p); ok=n=no=wr=ms=0
    print('\n'+p)
    for s,t in T.items():
        g=G.get(s,{})
        for c in C:
            n+=1; v=g.get(c,'（缺）').strip()
            if v==t[c]: ok+=1
            else: print(f'  x {s} {c}：正確 {t[c]}，Gemini {v}')
        if not t['單號'].isdigit(): continue
        v=g.get('單號','').strip()
        if v==t['單號']: no+=1
        elif v.isdigit(): wr+=1; print(f'  x {s} 單號：正確 {t["單號"]}，Gemini {v}')
        else: ms+=1
    print(f'  記帳欄位 {ok}/{n} 正確；單號 對 {no}、錯 {wr}、沒讀出來 {ms}')
