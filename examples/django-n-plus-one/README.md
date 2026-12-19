# Django ORM with SQLite

Run these commands from this directory. The project creates an in-memory
SQLite test database, so there is no server to start.

```sh
python -m pip install "../..[django]" pytest-django
python -m pytest -q tests/test_books.py
python -m pytest -q tests/test_books_fixed.py
```

The first test compares the correct result, but reading `book.author.name`
issues an extra query for each book. pytest-queryguard reports the extra
queries at the end of the test:

```text
queryguard: N+1 detected

  Book.author was lazy-loaded 3 times
  first at library/catalog.py:6 in book_lines
```

The second test calls `Book.objects.select_related("author")`. That loads
the authors in the query for the books, so the same result passes without
the extra queries. The writes in the fixture are outside the measured
test body.
