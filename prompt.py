PROMPT = """Answer using ONLY the context below.
List the chunk ids you used in sources, like people_time-off.md#0.
If the context does not contain the answer, set found to false and answer "I don't know".

Context:
{context}

Question: {question}"""

def build(question, hits): #question + hits + prompt merging
    context = "\n\n".join(f"[{h['id']}]\n{h['text']}" for h in hits)
    return PROMPT.format(context=context, question=question)

if __name__ == "__main__":
    from retrieve import retrieve
    q = "Can employees do paid side gigs?"
    print(build(q, retrieve(q, k=4)))