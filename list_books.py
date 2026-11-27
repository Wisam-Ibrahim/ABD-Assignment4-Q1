"""Query and display a list of all books in the database."""
import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "bookstore.settings")
django.setup()

from books.models import Book

books = Book.objects.all()

print("=" * 90)
print("LIST OF ALL BOOKS")
print("=" * 90)
print(f"{'ID':<4}{'Title':<26}{'Author':<22}{'Published':<14}{'ISBN':<14}")
print("-" * 90)
for b in books:
    print(f"{b.id:<4}{b.title:<26}{b.author:<22}{str(b.published_date):<14}{b.isbn:<14}")
print("-" * 90)
print(f"Total books: {books.count()}")
