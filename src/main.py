import csv
from pathlib import Path

import requests


OPENLIBRARY_SEARCH_URL = "https://openlibrary.org/search.json"


def fetch_books(limit: int = 50, query: str = "python") -> list[dict]:
    params = {"q": query, "limit": limit}

    session = requests.Session()
    session.headers.update(
        {
            "User-Agent": "openlibrary-task/1.0 (learning project)",
            "Accept": "application/json",
        }
    )

    response = session.get(OPENLIBRARY_SEARCH_URL, params=params, timeout=20)
    # برای دیباگ اگر باز خطا شد:
    if response.status_code != 200:
        print("Status:", response.status_code)
        print("Final URL:", response.url)
        print("Body:", response.text[:500])
    response.raise_for_status()

    data = response.json()
    return data.get("docs", [])


def filter_books_after_2000(docs: list[dict]) -> list[dict]:
    filtered = []
    for d in docs:
        year = d.get("first_publish_year")
        if isinstance(year, int) and year > 2000:
            filtered.append(d)
    return filtered


def to_rows(docs: list[dict]) -> list[dict]:
    rows = []
    for d in docs:
        title = str(d.get("title") or "").strip()
        authors = d.get("author_name") or []
        if not isinstance(authors, list):
            authors = []
        authors_str = ", ".join([str(a) for a in authors if a])

        rows.append(
            {
                "title": title,
                "authors": authors_str,
                "first_publish_year": d.get("first_publish_year"),
                "edition_count": int(d.get("edition_count") or 0),
                "key": str(d.get("key") or ""),
            }
        )

    rows.sort(key=lambda r: (r["first_publish_year"], (r["title"] or "").lower()))
    return rows


def write_csv(rows: list[dict], output_path: Path) -> None:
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
