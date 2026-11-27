"""Populate the database with sample book data."""
import os
import datetime
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "bookstore.settings")
django.setup()

from books.models import Book

Book.objects.all().delete()

sample_books = [
    ("To Kill a Mockingbird", "Harper Lee", datetime.date(1960, 7, 11), "9780061120084"),
    ("1984", "George Orwell", datetime.date(1949, 6, 8), "9780451524935"),
    ("Pride and Prejudice", "Jane Austen", datetime.date(1813, 1, 28), "9780141439518"),
    ("The Great Gatsby", "F. Scott Fitzgerald", datetime.date(1925, 4, 10), "9780743273565"),
    ("The Hobbit", "J.R.R. Tolkien", datetime.date(1937, 9, 21), "9780547928227"),
]

for title, author, pub_date, isbn in sample_books:
    Book.objects.create(title=title, author=author, published_date=pub_date, isbn=isbn)

print(f"{Book.objects.count()} sample books added to the database.")
