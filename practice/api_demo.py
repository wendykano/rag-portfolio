import requests  # 匯入 requests 套件

url = "https://jsonplaceholder.typicode.com/todos/1"  # 要呼叫的 API 網址（第 1 筆待辦事項）

try:  # 嘗試執行可能出錯的程式
    r = requests.get(url, timeout=10)  # 發出 GET 請求，最多等 10 秒
    r.raise_for_status()  # 狀態碼是錯誤碼時丟出例外
    data = r.json()  # 把 JSON 轉成字典
    print(data["title"])  # 印出 title 欄位
except requests.exceptions.HTTPError:  # 接住「狀態碼錯誤」
    print("狀態碼錯誤：", r.status_code)  # 印出是哪個狀態碼
except requests.exceptions.Timeout:  # 接住「等太久」
    print("逾時：伺服器太久沒回應")  # 顯示提示
except requests.exceptions.ConnectionError:  # 接住「連不上」
    print("連線失敗：請檢查網路或網址")  # 顯示提示