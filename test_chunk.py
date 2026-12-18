from pydantic import ValidationError    # 把這個錯誤的名字拿進來，except 才認得
import json                      # 載入 json 工具，用來讀 chunks.json
from models import Chunk         # 從 models.py 把我們定義的 Chunk 模型拿進來

with open("data/chunks.json", encoding="utf-8") as f:   # 打開區塊檔案
    chunks = json.load(f)        # 讀進來，變成一個清單，裡面有 594 個字典

first = chunks[0]                # 取出第一塊（只有 source 和 text 兩格）
print(first)                     # 先印出來看看

first["article"] = first["text"].split("\n")[0]    # 幫 first 補上article(條號)這一格
c = Chunk.model_validate(first)    # 把第一塊字典交給 Chunk 檢查
print(c)                           # 如果檢查通過，印出模型物件

bad = {"source": "osh_act.txt", "text": 123, "article": "第 1 條"}   # text 故意放數字，不是字串

try:                                       # 試著檢查，若出錯就跳到 except
    Chunk.model_validate(bad)              # 把壞資料交給 Chunk 檢查
except ValidationError as e:                          # 接住 Pydantic 的驗證錯誤
    print(e)                               # 印出錯誤說明
