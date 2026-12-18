

from load import load
from chunk import chunk

import json
import numpy as np 
from pathlib import Path
from sentence_transformers import SentenceTransformer


def build_records(folder="docs"):
    records = []
    for d in load(folder):          #calling the load folder
        for j, piece in enumerate(chunk(d["text"])): #for each chunk(piece)(it gets the text from the load.py and feed it into the chunk.py main function and here "piece" is the chunk that we are handling in our looop. )
            records.append({"id": f"{d['source']}#{j}",  #appending the card(index) we created and appending to records list. 
                            "source": d["source"],
                            "text": piece})


    return records


#building index (embeddings)

def build_index(folder="docs", out="index"):
    records = build_records(folder)
    model = SentenceTransformer("all-MiniLM-L6-v2")
    vecs = model.encode([r["text"] for r in records], normalize_embeddings=True)
    Path(out).mkdir(exist_ok=True)
    np.save(Path(out) / "vectors.npy", vecs)
    with open(Path(out) / "chunks.json", "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False)
    return records, vecs

if __name__ == "__main__":
    records, vecs = build_index()
    print(vecs.shape)    



