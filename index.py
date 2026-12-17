from load import load
from chunk import chunk

def build_records(folder="docs"):
    records = []
    for d in load(folder):          #calling the load folder
        for j, piece in enumerate(chunk(d["text"])): #for each chunk(piece)(it gets the text from the load.py and feed it into the chunk.py main function and here "piece" is the chunk that we are handling in our looop. )
            records.append({"id": f"{d['source']}#{j}",  #appending the card(index) we created and appending to records list. 
                            "source": d["source"],
                            "text": piece})


    return records

#if call from the same file instead of the main file. 

if __name__ =="__main__":
     records = build_records()
     print(f"records: {len(records)}")
     print(records[0]["id"])
     print(records[1]["id"])
     print(records[49]["id"])