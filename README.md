# Vector Embeddings — Sentence Similarity

A small experiment using [`sentence-transformers`](https://www.sbert.net/) to turn sentences into
vector embeddings and measure how similar they are with cosine similarity.

## What it does

`main.py` encodes two sentences with the `all-MiniLM-L6-v2` model and prints their cosine
similarity score (closer to `1.0` = more similar in meaning).

## Run it

```bash
python -m venv personal
source personal/bin/activate      # Windows: personal\Scripts\activate
pip install -r requirements.txt
python main.py
```

## Notes

The virtual environment (`personal/`) is gitignored — install dependencies from
`requirements.txt` instead.
