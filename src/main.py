import csv
from pathlib import Path
from typing import List, TypedDict, Optional

import requests

OPENLIBRARY_SEARCH_URL = "https://openlibrary.org/search.json"


class OpenLibraryDoc(TypedDict, total=False):
    title: str
    author_name: List[str]
    first_publish_year: int
    edition_count: int
    key: str


class BookRow(TypedDict):
    title: str
    authors: str
    first_publish_year: Optional[int]
    edition_count: int
    key: str


def create_session() -> requests.Session:
    session = requests.Session()
    session.headers.update(
        {
            "User-Agent": "openlibrary-task/1.0 (learning project)",
            "Accept": "application/json",
        }
    )
    return session


def fetch_books(limit: int = 50, query: str = "python") -> List[OpenLibraryDoc]:
    params = {"q": query, "limit": limit}

    session = create_session()
    response = session.get(OPENLIBRARY_SEARCH_URL, params=params, timeout=20)

    if response.status_code != 200:
        print("Status:", response.status_code)
        print("Final URL:", response.url)
        print("Body:", response.text[:500])

    response.raise_for_status()
    data = response.json()
    return data.get("docs", [])


def filter_books_after_2000(docs: List[OpenLibraryDoc]) -> List[OpenLibraryDoc]:
    return [
        d
        for d in docs
        if isinstance(d.get("first_publish_year"), int) and d["first_publish_year"] > 2000
    ]


def to_rows(docs: List[OpenLibraryDoc]) -> List[BookRow]:
    rows: List[BookRow] = []

    for d in docs:
        title = str(d.get("title") or "").strip()

        authors = d.get("author_name") or []
        if not isinstance(authors, list):
            authors = []
        authors_str = ", ".join(str(a) for a in authors if a)

        rows.append(
            {
                "title": title,
                "authors": authors_str,
                "first_publish_year": d.get("first_publish_year"),
                "edition_count": int(d.get("edition_count") or 0),
                "key": str(d.get("key") or ""),
            }
        )

    rows.sort(key=lambda r: (r["first_publish_year"] or 0, (r["title"] or "").lower()))
    return rows


def write_csv(rows: List[BookRow], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = ["title", "authors", "first_publish_year", "edition_count", "key"]

    with output_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    docs = fetch_books(limit=50, query="python")
    filtered = filter_books_after_2000(docs)
    rows = to_rows(filtered)
    output_file = Path("output/books_after_2000.csv")
    write_csv(rows, output_file)
    print(f"Saved {len(rows)} books to {output_file}")


if __name__ == "__main__":
    main()
