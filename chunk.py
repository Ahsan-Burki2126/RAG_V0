# chunking the text 

def chunk(text,size=800,overlap=150):
    assert overlap<size     #if the overlap size is greater than the chunk_size automatically stops the program and return error.
    chunks = []
    start = 0 #strat from document zero 

    while start<len(text):                     # while the frame (the cutter ) is still withing the text and not outside.
        chunks.append(text[start:start+size])  #slicing the and appending the chunks into the chunk list.
        start+=size - overlap                   # increament the "start" value by size + (size - overlap).

    return[c.strip() for c in chunks if c.strip()] #list comprehension , for each c (chunk) in chunk keep the c.strip() if c.strip is not empty.( it removes spaces and line breaks from both ends of a string. It also drops pieces that were only whitespace.)


#if run from the same script this will call the chunk.py

if __name__ == "__main__":
    from load import load
    docs = load("docs")
    print(f"{docs[0]['source']}: {len(chunk(docs[0]['text']))} chunks")
    print(f"documents: {len(docs)}, total chunks: {sum(len(chunk(d['text'])) for d in docs)}") #for each document count its chunks and sum them up. 
