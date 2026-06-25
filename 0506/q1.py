import csv
import re
import sys

# 強制 stdout 使用 UTF-8（解決 Windows 終端機編碼問題）
sys.stdout.reconfigure(encoding='utf-8')

input_file = 'u1_new.csv'
output_file = 'q1_output.html'

schools = []

with open(input_file, encoding='utf-8-sig') as f:
    reader = csv.reader(f)
    next(reader)  # 跳過標題列
    for row in reader:
        if len(row) < 9:
            continue
        # 體系別欄位 (index 8)
        system = row[8]
        if '[2]技職' in system:
            name   = row[2]   # 學校名稱
            addr   = row[5]   # 地址，例如 [106]臺北市大安區基隆路四段43號
            phone  = row[6]   # 電話
            url    = row[7]   # 網址

            # 取出郵遞區號 + 地址主體，格式 [xxx]xxx...
            # 原始地址已包含 [xxx]，直接使用
            schools.append((name, addr, phone, url))

# 產生 HTML
html_lines = []
html_lines.append('<!DOCTYPE html>')
html_lines.append('<html lang="zh-TW">')
html_lines.append('<head><meta charset="UTF-8"><title>技職大專院校連結</title></head>')
html_lines.append('<body>')
html_lines.append('<h2>技職大專院校連結:(依資料的順序抓取)</h2>')
html_lines.append('<ul>')

for name, addr, phone, url in schools:
    html_lines.append(f'  <li>')
    html_lines.append(f'    <a href="{url}" target="_blank">{name}</a><br>')
    html_lines.append(f'    {addr} ({phone})')
    html_lines.append(f'  </li>')

html_lines.append('</ul>')
html_lines.append('</body>')
html_lines.append('</html>')

html_content = '\n'.join(html_lines)

with open(output_file, 'w', encoding='utf-8') as f:
    f.write(html_content)

# 同時在終端機顯示純文字預覽
print('技職大專院校連結:(依資料的順序抓取)\n')
for name, addr, phone, url in schools:
    print(f'{name}')
    print(f'{addr} ({phone})')
    print(f'→ {url}')
    print()

print(f'\n共 {len(schools)} 所技職大專院校')
print(f'HTML 已輸出至 {output_file}')
