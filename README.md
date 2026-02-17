# OpenLibrary Books CSV

## Day 1
Fetches 50 books from OpenLibrary Search API, filters books with first publish year > 2000, and writes a sorted CSV.

## Run (Windows)
```bat
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python -m src.main
```
## Day 3

### Test API
```bash
curl "https://openlibrary.org/search.json?q=python&limit=50"
```

### Postman
Postman collection export is located in:
`postman/openlibrary.postman_collection.json`

### Simple Web Page
Open the file below in your browser:
`frontend/index.html`
Then search for a book title (e.g., python).