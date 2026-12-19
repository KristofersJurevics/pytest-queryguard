from library.catalog import book_lines_fixed


def test_book_lines_fixed(books: list[str]) -> None:
    assert book_lines_fixed() == books
