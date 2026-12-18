import json                                  # 載入 json 工具
from models import Chunk                     # 拿進我們定義的 Chunk 模型
from pydantic import ValidationError         # 拿進驗證錯誤的名字

with open("data/chunks.json", encoding="utf-8") as f:   # 打開區塊檔案
    chunks = json.load(f)                    # 讀進來，變成 594 個字典的清單

ok = 0                                       # 計數：通過幾塊
bad = 0                                      # 計數：失敗幾塊

for item in chunks:                          # 一塊一塊處理
    item["article"] = item["text"].split("\n")[0]    # 補上條號這一格
    try:                                     # 試著檢查
        Chunk.model_validate(item)                    # 請你填：驗證這一塊
        ok = ok + 1                          # 通過就加 1
    except ValidationError:                            # 請你填：接住驗證錯誤
        bad = bad + 1                        # 失敗就加 1

print("通過", ok)                            # 印出通過數
print("失敗", bad)                           # 印出失敗數
