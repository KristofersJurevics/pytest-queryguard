import pytest
from library.models import Author, Book


@pytest.fixture
def books(db: None) -> list[str]:
    expected = []
    for i in range(3):
        author = Author.objects.create(name=f"author {i}")
        book = Book.objects.create(title=f"book {i}", author=author)
        expected.append(f"{book.title} by {author.name}")
    return expected
