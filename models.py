from pydantic import BaseModel

class Chunk(BaseModel):
    source: str     # 來源檔名
    text: str       # 條文內容
    article: str    # 段落編號（條號）