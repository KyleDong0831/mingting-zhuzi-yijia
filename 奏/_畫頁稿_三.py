# 畫醫家第三輪兩張頁稿。色一律從中書省 翰林/色.json 取名取號，腳本裡不寫 hex。
# 跑法：py -3.14 -X utf8 -I _畫頁稿_三.py
import json, os

庫 = "C:/Users/User/Documents/給claude fable 5.1 搞得唐朝中書省辦公室文檔/翰林/色.json"
inks = json.load(open(庫, encoding="utf-8"))["inks"]


def 色(名):
    return inks[名]["hex"]


紙, 墨, 淡墨, 石青, 碧螺春, 硃砂 = (色(n) for n in ("月白", "墨", "淡墨", "石青", "碧螺春", "硃砂"))
水底, 水淺, 赭 = 色("天水碧"), 色("天水碧-淺"), 色("赭石")

這裡 = os.path.dirname(os.path.abspath(__file__))
字 = "'Noto Serif TC','Source Han Serif TC','PMingLiU','Microsoft JhengHei',serif"

# 濕紙：墨與石色落紙，濃處聚邊角，位移+模糊讓邊上暈開，multiply 相滲，紙紋壓在最上
def 紙面(暈):
    塊 = "".join(
        f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" opacity="{o}"/>'
        for (x, y, rx, ry, c, o) in 暈
    )
    return f"""
<defs>
  <filter id="暈" x="-30%" y="-30%" width="160%" height="160%">
    <feTurbulence type="fractalNoise" baseFrequency="0.008 0.012" numOctaves="3" seed="11" result="n"/>
    <feDisplacementMap in="SourceGraphic" in2="n" scale="140" xChannelSelector="R" yChannelSelector="G" result="d"/>
    <feGaussianBlur in="d" stdDeviation="26"/>
  </filter>
  <filter id="紋" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="3"/>
    <feColorMatrix values="0 0 0 0 0.35  0 0 0 0 0.33  0 0 0 0 0.28  0 0 0 0.09 0"/>
  </filter>
</defs>
<rect width="1920" height="1080" fill="{紙}"/>
<g filter="url(#暈)" style="mix-blend-mode:multiply">{塊}</g>
"""

紋層 = '<rect width="1920" height="1080" filter="url(#紋)" pointer-events="none"/>'


def 頁(標籤, 內容, 暈):
    return f"""<!doctype html>
<html lang="zh-Hant"><head><meta charset="utf-8">
<title>{標籤}</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>
  html,body{{margin:0;background:{墨};}}
  body{{display:flex;justify-content:center;align-items:center;min-height:100vh}}
  svg{{width:min(100vw,177.78vh);height:auto;display:block;font-family:{字}}}
</style></head><body>
<svg viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{標籤}">
{紙面(暈)}
{內容}
{紋層}
</svg></body></html>"""


def t(x, y, s, size=32, w=400, c=None, anchor="start", ls=0):
    c = c or 墨
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{c}" '
            f'text-anchor="{anchor}" letter-spacing="{ls}">{s}</text>')


# ───────── 頁稿一：價尺 ─────────
x0, 比 = 160, 0.64               # 0 元 → x=160；每元 0.64 px，2,500 元 → 1760
X = lambda 元: x0 + 元 * 比
條y, 條h = 470, 96

一 = []
一.append(t(128, 120, "錢", 32, 600, 水底, ls=12))
一.append(t(128, 218, "一斤賣 1,700、賺 600，", 72, 900))
一.append(t(128, 306, "兩家客一個月進帳 1.7 萬", 72, 900, 石青))

# 三段：進 / 毛利 / 店家那份
一.append(f'<rect x="{X(0)}" y="{條y}" width="{X(1100)-X(0)}" height="{條h}" fill="{水底}"/>')
一.append(f'<rect x="{X(1100)}" y="{條y}" width="{X(1700)-X(1100)}" height="{條h}" fill="{碧螺春}"/>')
一.append(f'<rect x="{X(1700)}" y="{條y}" width="{X(2400)-X(1700)}" height="{條h}" fill="{淡墨}" opacity="0.55"/>')
一.append(t((X(0)+X(1100))/2, 條y+62, "進 1,100", 40, 900, 紙, "middle"))
一.append(t((X(1100)+X(1700))/2, 條y+62, "賺 600（35%）", 40, 900, 墨, "middle"))
一.append(t((X(1700)+X(2400))/2, 條y+62, "店家留 700", 36, 600, 墨, "middle"))

# 兩根核價的釘（上）與兩個估價的註（下）
def 釘(元, 標, y標, 色_=None, anchor="middle", dx=0):
    c = 色_ or 硃砂
    return (f'<line x1="{X(元)}" y1="{y標+14}" x2="{X(元)}" y2="{條y}" stroke="{c}" stroke-width="3"/>'
            + t(X(元)+dx, y標, 標, 28, 600, c, anchor))

一.append(釘(1400, "福大同最低一款零售 1,400【核】", 396, 硃砂, "end", 14))
一.append(釘(2400, "農會零售 2,400【核】", 396, 石青, "end", 14))
一.append(f'<line x1="{X(1500)}" y1="{條y-26}" x2="{X(1500)}" y2="{條y}" stroke="{墨}" stroke-width="3" stroke-dasharray="6 5"/>')
一.append(t(X(1500)+10, 條y-36, "底線 1,500", 28, 600, 墨))
一.append(t(X(1100), 條y+條h+52, "進價【估】", 28, 400, 墨, "middle"))
一.append(t(X(1700), 條y+條h+52, "賣價【估】", 28, 400, 墨, "middle"))
一.append(t(X(1700)+X(0)-X(0), 條y+條h+92, "零售 2,400 × 7 成", 24, 400, 水底, "middle"))

# 算式
一.append(t(128, 800, "2 家 × 5 斤 × 1,700 ＝ 17,000 元／月", 64, 900, 墨))
一.append(t(128, 866, "年營收 204,000　月毛利 6,000　年毛利 72,000【估】", 36, 600, 石青))

# 漏斗：60 → 9 → 2（寬按比例 ×10）
fx, fy = 128, 920
for i, (n, 單位, w) in enumerate([(60, "通", 600), (9, "家肯收樣", 90), (2, "家續訂", 20)]):
    y = fy + i * 44
    一.append(f'<rect x="{fx}" y="{y}" width="{w}" height="30" fill="{水底 if i<2 else 硃砂}" opacity="0.9"/>')
    一.append(t(fx + w + 16, y + 26, f"{n} {單位}【估】", 28, 600, 墨))
一.append(t(1760, 1010, "as-of 2026-10-20　醫家", 24, 400, 水底, "end"))

暈一 = [(210, 120, 520, 260, 水淺, 0.9), (1700, 980, 560, 220, 水底, 0.28),
       (1650, 140, 380, 180, 淡墨, 0.35), (500, 1040, 380, 120, 碧螺春, 0.5)]
open(os.path.join(這裡, "頁稿_三_一.html"), "w", encoding="utf-8").write(
    頁("醫家第三輪頁稿一　價尺", "\n".join(一), 暈一))

# ───────── 頁稿二：千格 ─────────
cols, rows, 格, 距 = 40, 25, 20, 24
gx, gy = 128, 300
二 = []
二.append(t(128, 120, "量", 32, 600, 水底, ls=12))
二.append(t(128, 218, "量不是病：兩家客一年", 72, 900))
二.append(t(128, 296 - 8, "只用三峽茶量的 0.13%", 72, 900, 石青))

# 一格 ≈ 53.97 公斤（53.97 公噸 ÷ 1,000）；各組格數 = 公斤 ÷ 53.97
# 我們 2 家 ×5 斤×12 月 = 120 斤 = 72 kg → 1.33 格
# 簡報 money 頁 12 家×10 斤×12 月 = 1,440 斤 = 864 kg → 16.0 格
# 儒家 69 家×20 斤×12 月 = 16,560 斤 = 9,936 kg → 184 格
組 = [  # (起列, 格數, 色, 不透明)
    (0, 1.33, 硃砂, 1.0),
    (3, 16.0, 石青, 0.9),
    (6, 184.0, 淡墨, 0.75),
]
gy += 40   # 讓出標題
# 底格
for r in range(rows):
    for c in range(cols):
        二.append(f'<rect x="{gx+c*距}" y="{gy+r*距}" width="{格}" height="{格}" fill="none" stroke="{水底}" stroke-opacity="0.45" stroke-width="1.5"/>')
# 色格
for (r0, n, c_, o) in 組:
    left = n
    r, c = r0, 0
    while left > 1e-9:
        w = min(1.0, left)
        二.append(f'<rect x="{gx+c*距}" y="{gy+r*距}" width="{格*w}" height="{格}" fill="{c_}" opacity="{o}"/>')
        left -= w
        c += 1
        if c == cols:
            c, r = 0, r + 1

# 右欄說明（與格組對齊）
rx = gx + cols * 距 + 56
def 引(y, x_end):
    return f'<line x1="{x_end}" y1="{y}" x2="{rx-14}" y2="{y}" stroke="{墨}" stroke-width="2" opacity="0.6"/>'

y1 = gy + 0 * 距 + 10
y2 = gy + 3 * 距 + 10
y3 = gy + 6 * 距 + 10
二.append(引(y1, gx + 2 * 距)); 二.append(t(rx, y1 + 10, "我們 2 家：72 公斤＝1.33 格", 32, 900, 硃砂))
二.append(t(rx, y1 + 46, "2 家 × 5 斤 × 12 月【估】", 24, 400, 墨))
二.append(引(y2, gx + 16 * 距)); 二.append(t(rx, y2 + 10, "簡報錢頁：864 公斤＝16 格", 32, 900, 石青))
二.append(t(rx, y2 + 46, "12 家 × 10 斤 × 12 月【估】", 24, 400, 墨))
二.append(引(y3, gx + 40 * 距)); 二.append(t(rx, y3 + 10, "儒家養千萬：9,936 公斤＝184 格", 32, 900, 墨))
二.append(t(rx, y3 + 46, "69 家 × 20 斤 × 12 月【估】，占 18.4%", 24, 400, 墨))
二.append(t(rx, gy + 12 * 距 + 10, "一千格＝三峽 2025 年產 53.97 公噸【核】", 32, 600, 水底))
二.append(t(rx, gy + 12 * 距 + 52, "一格約 54 公斤【算】", 28, 400, 水底))
二.append(t(rx, gy + 17 * 距, "病在名單：有沒有人", 40, 900, 墨))
二.append(t(rx, gy + 17 * 距 + 52, "肯付 1,700 收一款綠茶", 40, 900, 墨))
二.append(t(1760, 1040, "料冊 H8｜as-of 2026-10-20　醫家", 24, 400, 水底, "end"))

暈二 = [(200, 110, 520, 220, 水淺, 0.9), (1750, 900, 520, 260, 水底, 0.25),
       (1500, 120, 400, 160, 淡墨, 0.35), (260, 1040, 360, 110, 碧螺春, 0.45)]
open(os.path.join(這裡, "頁稿_三_二.html"), "w", encoding="utf-8").write(
    頁("醫家第三輪頁稿二　千格", "\n".join(二), 暈二))
print("ok")
