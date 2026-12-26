from dotenv import load_dotenv  # 從 python-dotenv 匯入「讀取 .env 檔」的函式
from google import genai  # 匯入 Google 的 genai 套件

load_dotenv()  # 把 .env 裡的 GEMINI_API_KEY 載入成環境變數
client = genai.Client()  # 建立 client，教材第 2 步那行，它會自動去環境變數找金鑰
print("client 建好了")  # 沒有出錯就會印出這行，代表金鑰有讀到

import json  # 匯入內建的 json 套件，用來讀 chunks.json

with open("data/chunks.json", encoding="utf-8") as f:  # 打開切好的區塊檔，指定 utf-8 才讀得到中文
    chunks = json.load(f)  # 把 JSON 檔讀成 Python 的 list（教材沒有，D5／D6 處理 JSON 時用過）

chunk = chunks[118]  # 取第 118 塊（list 的編號從 0 開始）
text = chunk["text"]  # 取出這塊的條文內容那一欄
print(chunk["source"])  # 印出來源檔名
print(text)  # 印出條文內容，確認拿對了

doc = f"title: none | text: {text}"  # 教材說 embedding-2 要在「文件」前面加格式；沒有標題就寫 title: none

result = client.models.embed_content(  # 呼叫嵌入的方法，段 ③ 學過，名字有底線
    model="gemini-embedding-2",  # 用哪個模型，教材嵌入頁最新的那個
    contents=doc,  # 要轉成向量的文字，用上一行做好的那個變數（不要加引號）
)  # 呼叫結束，結果存在 result

vector = result.embeddings[0].values  # 取出第一個嵌入的那一串數字（段 ③ 補充過的 .values）
print(len(vector))  # 印出這串數字有幾個（維度）
print(vector[:5])  # 只印前 5 個，不要印全部，3072 個會洗版