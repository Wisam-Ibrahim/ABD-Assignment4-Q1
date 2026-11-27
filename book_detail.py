"""Query and display details of a specific book by its primary key (ID).

Usage:  python book_detail.py <book_id>
"""
import os
import sys
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "bookstore.settings")
django.setup()

from books.models import Book

book_id = int(sys.argv[1]) if len(sys.argv) > 1 else 1

try:
    book = Book.objects.get(pk=book_id)
    print("=" * 50)
    print(f"BOOK DETAILS (ID = {book.pk})")
    print("=" * 50)
    print(f"Title          : {book.title}")
    print(f"Author         : {book.author}")
    print(f"Published Date : {book.published_date}")
    print(f"ISBN           : {book.isbn}")
except Book.DoesNotExist:
    print(f"No book found with ID {book_id}.")
