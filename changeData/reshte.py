import pandas as pd
import json
from collections import OrderedDict

# -----------------------------
# تنظیمات
# -----------------------------
input_excel = "reshteh.xlsx"
output_json = "reshte.json"

# -----------------------------
# خواندن فایل اکسل
# -----------------------------
df = pd.read_excel(input_excel, header=0, dtype=str)

# فقط ستون‌های A,B,C
df = df.iloc[:, :3]

result = OrderedDict()

for _, row in df.iterrows():

    branch = str(row.iloc[0]).strip()      # ستون A
    name   = str(row.iloc[1]).strip()      # ستون B
    code   = str(row.iloc[2]).strip()      # ستون C

    # حذف NaN
    if branch == "nan" or name == "nan":
        continue

    # حذف صفرهای ابتدای کد رشته
    code = code.lstrip("0")

    if branch not in result:
        result[branch] = []

    result[branch].append({
        "name": name,
        "code": code
    })

# -----------------------------
# ذخیره فایل JSON
# -----------------------------
with open(output_json, "w", encoding="utf-8") as f:
    json.dump(result, f, ensure_ascii=False, indent=2)

print("فایل با موفقیت ساخته شد.")
print(output_json)