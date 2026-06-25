from collections import Counter
import re

with open('names-10000.txt', 'r', encoding='utf-8') as f:
    text = f.read()

cleaned_text = re.sub(r'\\s*', '', text)
names = [name.strip() for name in cleaned_text.split(',') if name.strip()]

print(f"確認總資料筆數：{len(names)} 筆\n" + "-"*20)

surnames = [name[0] for name in names]
surname_counts = Counter(surnames)

for surname, count in surname_counts.most_common():
    print(f"姓氏 {surname}：{count} 人")