import json
import numpy as np 
from pathlib import Path
from sentence_transformers import SentenceTransformer


model = SentenceTransformer("all-MiniLM-L6-v2")
vecs = np.load(Path("index") / "vectors.npy") #reads the number table back from the file
with open(Path("index")/"chunks.json",encoding="utf-8") as f: #read the label cards back from the file
    records = json.load(f)


def retrieve(question, k=4):
    q = model.encode(question,normalize_embeddings=True) #turns the question into 384 numbers
    scores = vecs @ q #matrix multiplication , every chunk gets multpied by vector number (the 384 numbers) and give us 276 scores (as the numnber of chunks)
    top = np.argsort(-scores)[:k] #gives the positions of the "k" best scores
    return [records[i] | {"score": float(scores[i])} for i in top] #add the scored to the records or we can say merge the records and score


if __name__ == "__main__":
    questions =[
        "what is the minimum time off per year?",
        "when do us employees get paid?",
        "How much does the US 401k match?",
        "What is the monthly spending limit on the company card?",
        "Can employees do paid side gigs?",
        "What is the dress code?",
    ]
    for question in questions:
        print(question)
        for h in retrieve(question, k=3):
            print(f"   {h['score']:.2f}  {h['id']}")