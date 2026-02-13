# OpenLibrary Books CSV

Fetches 50 books from OpenLibrary Search API, filters books with first publish year > 2000, and writes a sorted CSV.

## Run (Windows)
```bat
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python -m src.main
