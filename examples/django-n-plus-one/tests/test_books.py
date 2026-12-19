from library.catalog import book_lines


def test_book_lines(books: list[str]) -> None:
    assert book_lines() == books
