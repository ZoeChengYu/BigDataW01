import csv
import sys

sys.stdout.reconfigure(encoding='utf-8')

input_file  = 'students.csv'
output_file = 'q3_output.html'

# 欄位索引（0-based）
COL_SCHOOL_CODE = 1
COL_DEPT_NAME   = 4
COL_DAY_TYPE    = 5   # D 日 / N 職 ...
COL_LEVEL       = 6   # B 四技 / M 碩士 ...
COL_Y1_M        = 12
COL_Y1_F        = 13
COL_Y2_M        = 14
COL_Y2_F        = 15
COL_Y3_M        = 16
COL_Y3_F        = 17
COL_Y4_M        = 18
COL_Y4_F        = 19

TARGET_SCHOOL_CODE = '25'   # 國立臺北科技大學
TARGET_DAY_TYPE    = 'D 日'
TARGET_LEVEL       = 'B 四技'
# 不篩選學年度，全部包含（與參考圖格式一致）

rows = []

with open(input_file, encoding='utf-8-sig') as f:
    reader = csv.reader(f)
    next(reader)  # 跳過標題
    for row in reader:
        if len(row) < 20:
            continue
        if (row[COL_SCHOOL_CODE] == TARGET_SCHOOL_CODE
                and row[COL_DAY_TYPE].strip() == TARGET_DAY_TYPE
                and row[COL_LEVEL].strip() == TARGET_LEVEL):

            dept  = row[COL_DEPT_NAME]
            y1m   = int(row[COL_Y1_M] or 0)
            y1f   = int(row[COL_Y1_F] or 0)
            y2m   = int(row[COL_Y2_M] or 0)
            y2f   = int(row[COL_Y2_F] or 0)
            y3m   = int(row[COL_Y3_M] or 0)
            y3f   = int(row[COL_Y3_F] or 0)
            y4m   = int(row[COL_Y4_M] or 0)
            y4f   = int(row[COL_Y4_F] or 0)
            total = y1m + y1f + y2m + y2f + y3m + y3f + y4m + y4f
            rows.append((dept, y1m, y1f, y2m, y2f, y3m, y3f, y4m, y4f, total))

# 終端機預覽
print(f"共 {len(rows)} 筆資料")

# ── 產生 HTML ──────────────────────────────────────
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
