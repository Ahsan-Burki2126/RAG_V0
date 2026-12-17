from pathlib import Path

#load the document
def load(folder):
    docs = []
    for p in sorted(Path(folder).iterdir()):
        if p.suffix in (".txt",".md"):
            docs.append({"source":p.name,"text":p.read_text(encoding="utf-8")})

    return docs


#if someone runs this file directly the load(docs) will be loaded from here.

if __name__ == "__main__":
    docs = load("docs")
    print(len(docs))

    print(docs[0]["source"] , len(docs[0]["text"]))
    