# RAG v0: Ask the PostHog Handbook

A small question-answering tool written in plain Python, with no RAG framework.
You ask a question, it finds the most relevant parts of 16 handbook documents,
and Gemini answers using only those parts, with citations (file + chunk id).
If the documents do not cover the question, it says "I don't know".

## How to run

1. Install [uv](https://docs.astral.sh/uv/).
2. Get a free Gemini API key at https://aistudio.google.com/apikey
3. Set the key as an environment variable in your terminal. Never put it in a file or commit it.
   - Git Bash / Mac / Linux: `export GEMINI_API_KEY="your-key"`
   - Windows PowerShell: `$env:GEMINI_API_KEY="your-key"`
4. 4. Clone and run:

```
git clone https://github.com/Ahsan-Burki2126/RAG_V0.git
cd RAG_V0
uv run ask.py "How many days of paid time off do employees get?"
```

Repo: [github.com/Ahsan-Burki2126/RAG_V0](https://github.com/Ahsan-Burki2126/RAG_V0)
Demo video (under 2 minutes): [Watch on Loom](https://www.loom.com/share/28d29a24c91d4a29aaa40fe9316d50c1)

The first run downloads the embedding model and builds the index automatically
(about a minute). Later runs are fast. To force a rebuild, delete the `index/` folder.

Example output:

```
PostHog matches up to 4% for the US 401k plan.

Sources:
- people_benefits.md#6
- people_benefits.md#5
```

Five full examples, including a correct refusal, are in [examples.md](examples.md).

## How it works

Index time (once, saved to `index/`):

1. Load every `.md` / `.txt` file in `docs/` (`load.py`)
2. Split each file into overlapping chunks (`chunk.py`)
3. Embed every chunk with `all-MiniLM-L6-v2` (384 numbers each, normalized) and save
   `vectors.npy` and `chunks.json` (`index.py`)

Query time (every question, `ask.py`):

1. Embed the question and take the 5 chunks with the highest cosine similarity (`retrieve.py`)
2. Safety net 1: if the best score is below the cutoff, answer "I don't know" without calling the LLM
3. Build a prompt with only those 5 chunks (`prompt.py`) and ask Gemini for a structured answer
   (`answer`, `sources`, `found`)
4. Safety net 2: keep only citations that were really among the retrieved chunks. If none remain,
   or `found` is false, answer "I don't know"

Documents are embedded once and saved. Only the question is embedded per query.

## Chunk size: 800 characters, 150 overlap

- **800 characters** is about one or two paragraphs. The embedding model silently cuts off
  long input (about 256 word-pieces), so chunks must stay short. Smaller chunks (for example 200)
  lose the context around a fact. Much larger chunks blur several topics into one vector and
  the search gets less precise.
- **150 overlap** means a sentence cut at the end of one chunk is repeated at the start of the
  next, so a fact that falls on a boundary is still found whole in at least one chunk.
- This gives 276 chunks from 16 documents.

## Documents

The 16 files in `docs/` are pages from the public PostHog company handbook
(repository `PostHog/posthog.com`, folder `contents/handbook/`). Content under `/contents/`
is MIT licensed (copyright PostHog Inc.). The license text is in `THIRD_PARTY_LICENSE.txt`
and the file list with origins is in `SOURCES.md`.

I cleaned the files by replacing the YAML header with a `# Title` line and removing
`import` lines and JSX/HTML tags. The text itself is unchanged. They are public documents,
and no private documents are included.

## Choosing the "I don't know" cutoff: 0.35

I tested retrieval on six questions. Correct top results scored 0.47 to 0.60 (time off 0.57,
payroll 0.53, 401k 0.47, spending limit 0.54, side gigs 0.60). The question the documents
do not cover ("dress code") scored 0.27. I put the cutoff between them, at 0.35.
This is based on a small test set, so it is a reasonable starting value, not a tuned one.

## Models

- Embeddings: `all-MiniLM-L6-v2` (sentence-transformers), runs locally
- Answers: Gemini `gemini-3.5-flash-lite` via the `google-genai` library. Larger Gemini models were
  too slow on the free tier for this request size.

## Project files

| File                                    | Purpose                                             |
| --------------------------------------- | --------------------------------------------------- |
| `ask.py`                                | Entry point: question in, answer with citations out |
| `load.py`                               | Reads documents from `docs/`                        |
| `chunk.py`                              | Splits text into overlapping chunks                 |
| `index.py`                              | Embeds chunks and saves the index                   |
| `retrieve.py`                           | Cosine-similarity top-k search                      |
| `prompt.py`                             | Prompt template                                     |
| `examples.md`                           | Five example questions and answers                  |
| `SOURCES.md`, `THIRD_PARTY_LICENSE.txt` | Where the documents came from, and their license    |

## Known limits

- Chunks are cut at a fixed character count, so a chunk can start or end in the middle of a word.
  The overlap hides most of the damage, but splitting by heading or sentence would be cleaner.
- Embeddings are weak on exact numbers and codes. A typo such as "104k" instead of "401k"
  retrieved the wrong chunk (score 0.26). Combining keyword search with vector search would help.
- The 0.35 cutoff comes from six test questions only.
- Only `.md` and `.txt` files are loaded. PDF support is not included.
- Gemini needs an internet connection and a valid API key.

## Security

The API key is read only from the `GEMINI_API_KEY` environment variable. No key is stored in
this repository or its Git history. `.env` and `.venv/` are in `.gitignore`.
