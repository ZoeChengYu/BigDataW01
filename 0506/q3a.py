import openpyxl
import sys

sys.stdout.reconfigure(encoding='utf-8')

input_file  = '114_students.xlsx'
output_file = 'q3a_output.html'

# 欄位索引（0-based，openpyxl values_only tuple）
# 0:學年度, 1:學校代碼, 2:學校名稱, 3:科系代碼, 4:科系名稱,
# 5:日間/進修別, 6:等級別, 7:總計, 8:男生計, 9:女生計,
# 10:華語男, 11:華語女,
# 12:一年級男生, 13:一年級女生,
# 14:二年級男生, 15:二年級女生,
# 16:三年級男生, 17:三年級女生,
# 18:四年級男生, 19:四年級女生, ...

TARGET_SCHOOL_CODE = '0025'   # 國立臺北科技大學（xlsx 格式）
TARGET_DAY_TYPE    = 'D 日'
TARGET_LEVEL       = 'B 四技'

wb = openpyxl.load_workbook(input_file)
ws = wb.active

rows = []

for row in ws.iter_rows(min_row=2, values_only=True):
    if len(row) < 20:
        continue
    school_code = str(row[1]).strip()
    day_type    = str(row[5]).strip()
    level       = str(row[6]).strip()

    if (school_code == TARGET_SCHOOL_CODE
            and day_type == TARGET_DAY_TYPE
            and level == TARGET_LEVEL):

        dept  = row[4]
        y1m   = int(row[12] or 0)
        y1f   = int(row[13] or 0)
        y2m   = int(row[14] or 0)
        y2f   = int(row[15] or 0)
        y3m   = int(row[16] or 0)
        y3f   = int(row[17] or 0)
        y4m   = int(row[18] or 0)
        y4f   = int(row[19] or 0)
        total = y1m + y1f + y2m + y2f + y3m + y3f + y4m + y4f
        rows.append((dept, y1m, y1f, y2m, y2f, y3m, y3f, y4m, y4f, total))

print(f'共 {len(rows)} 個科系')

# ── 產生 HTML（與題目3格式相同）──────────────────────
html = []
html.append('<!DOCTYPE html>')
html.append('<html lang="zh-TW">')
html.append('''<head>
<meta charset="UTF-8">
<title>台北科技大學四年制學生數</title>
<style>
  body {
    font-family: "Microsoft JhengHei", "Arial", sans-serif;
    padding: 20px;
    background: #fff;
  }
  .title {
    text-align: center;
    font-size: 16px;
    font-weight: bold;
    margin-bottom: 6px;
  }
  table {
    border-collapse: collapse;
    width: auto;
    margin: 0 auto;
  }
  th, td {
    border: 1px solid #000;
    padding: 4px 8px;
    text-align: center;
    font-size: 13px;
    font-weight: bold;
    white-space: nowrap;
  }
  th {
    background: #fff;
    color: #000;
  }
  td.dept {
    text-align: center;
  }
</style>
</head>''')
html.append('<body>')
html.append('<div class="title">台北科技大學四年制學生數</div>')
html.append('<table>')
html.append('<thead>')
html.append('<tr>')
html.append('  <th>科系名稱</th>')
html.append('  <th>一年級男生</th>')
html.append('  <th>一年級女生</th>')
html.append('  <th>二年級男生</th>')
html.append('  <th>二年級女生</th>')
html.append('  <th>三年級男生</th>')
html.append('  <th>三年級女生</th>')
html.append('  <th>四年級男生</th>')
html.append('  <th>四年級女生</th>')
html.append('  <th>人數合計</th>')
html.append('</tr>')
html.append('</thead>')
html.append('<tbody>')

for r in rows:
    html.append('<tr>')
    html.append(f'  <td class="dept">{r[0]}</td>')
    for v in r[1:]:
        html.append(f'  <td>{v}</td>')
    html.append('</tr>')

html.append('</tbody>')
html.append('</table>')
html.append('</body>')
html.append('</html>')

with open(output_file, 'w', encoding='utf-8') as f:
    f.write('\n'.join(html))

print(f'HTML 已輸出至 {output_file}')

'''
# 終端機預覽（使用 unicodedata 修正中文雙寬字元對齊問題）
import unicodedata

def str_width(s):
    """計算字串的實際終端機顯示寬度（中文=2，英數=1）"""
    return sum(2 if unicodedata.east_asian_width(c) in ('W', 'F', 'A') else 1 for c in str(s))

def ljust_cjk(s, width):
    """依顯示寬度對齊左補空格"""
    s = str(s)
    pad = width - str_width(s)
    return s + ' ' * max(pad, 0)

def rjust_cjk(s, width):
    """依顯示寬度對齊右補空格"""
    s = str(s)
    pad = width - str_width(s)
    return ' ' * max(pad, 0) + s

COL1 = 40   # 科系名稱欄顯示寬度
COL_N = 6   # 數字欄顯示寬度

# 表頭列
headers = ['科系名稱', '1男', '1女', '2男', '2女', '3男', '3女', '4男', '4女', '合計']
header_line = ljust_cjk(headers[0], COL1)
for h in headers[1:]:
    header_line += rjust_cjk(h, COL_N)

print(f'\n{header_line}')
print('-' * (COL1 + COL_N * 9))
for r in rows:
    line = ljust_cjk(r[0], COL1)
    for v in r[1:]:
        line += rjust_cjk(str(v), COL_N)
    print(line)
'''
