from fastapi import FastAPI
from pydantic import BaseModel
from collections import Counter
import re

app = FastAPI(title="Keyphrase API")

class ExtractRequest(BaseModel):
    text: str
    top_k: int = 8

STOP = set("""
the of a an to and or for in on with from by at as is are was were be been being
this that these those into over under above below about it its their our your you
""".split())

WORD = re.compile(r"[A-Za-z][A-Za-z0-9\-]+")

@app.post("/extract")
def extract(req: ExtractRequest):
    tokens = [w.lower() for w in WORD.findall(req.text)]
    tokens = [t for t in tokens if t not in STOP and len(t) > 2]
    counts = Counter(tokens)
    top = counts.most_common(max(1, req.top_k))
    phrases = [{"text": k, "score": float(v)} for k, v in top]
    return {"phrases": phrases}
