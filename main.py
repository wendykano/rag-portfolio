files = ["osh_act.txt", "health_protection_rules.txt", "labor_standards_act.txt", "leave_rules.txt", "osh_facility_rules.txt"]

total = 0
all_chunks = [] #迴圈的外面，先建一個總清單

for name in files:
    with open("data/" + name, encoding="utf-8") as f:
        text = f.read()
    chunks = text.split("\n\n")
    articles = []
    for chunk in chunks:
        chunk = chunk.strip()
        if chunk.startswith("第") and chunk[2].isdigit():
            articles.append({"source": name, "text": chunk})
            #字典是「名稱：內容」成對的資料 "source" 對應檔名 name,"text" 對應這一塊 chunk (兩個變數，不加引號)

    all_chunks.extend(articles) #總清單all_chunks,並把每份的 articles 都加進去
    print(name, len(articles))
    total = total + len(articles)

print("總共", total)
print(all_chunks[0])
print(len(all_chunks))

import json

with open("data/chunks.json", "w", encoding="utf-8") as f:
    json.dump(all_chunks, f, ensure_ascii=False, indent=2)

with open("data/chunks.json", encoding="utf-8") as f:
    loaded = json.load(f)

print(len(loaded))
print(loaded[0]["source"])