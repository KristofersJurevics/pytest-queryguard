from library.models import Book


def book_lines() -> list[str]:
    books = Book.objects.order_by("pk")
    return [f"{book.title} by {book.author.name}" for book in books]


def book_lines_fixed() -> list[str]:
    books = Book.objects.select_related("author").order_by("pk")
    return [f"{book.title} by {book.author.name}" for book in books]
