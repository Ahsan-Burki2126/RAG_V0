import os
import sys
from pathlib import Path
from google import genai
from pydantic import BaseModel
from prompt import build

if "GEMINI_API_KEY" not in os.environ:
    sys.exit('Missing GEMINI_API_KEY. See README, "How to run".')

if len(sys.argv) < 2:
    sys.exit('Usage: uv run ask.py "your question"')
question = sys.argv[1]

if not (Path("index") / "vectors.npy").exists():
    from index import build_index
    build_index()

from retrieve import retrieve   # must come AFTER the index exists

# Safety net 1: refuse when nothing matches
CUTOFF = 0.35
hits = retrieve(question, k=5)

if hits[0]["score"] < CUTOFF:
    print("I don't know. The documents do not cover this question.")
    sys.exit(0)

# Ask Gemini for a structured answer
class Answer(BaseModel):
    answer: str
    sources: list[str]
    found: bool

client = genai.Client()
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=build(question, hits),
    config={
        "response_mime_type": "application/json",
        "response_json_schema": Answer.model_json_schema(),
    },
)
result = Answer.model_validate_json(response.text)

# Safety net 2: keep only citations that were really retrieved
valid_ids = {h["id"] for h in hits}
sources = [s.strip("[] ") for s in result.sources]
sources = [s for s in sources if s in valid_ids]

if not result.found or not sources:
    print("I don't know. The documents do not cover this question.")
    sys.exit(0)

print(result.answer)
print("\nSources:")
for s in sources:
    print(f"- {s}")