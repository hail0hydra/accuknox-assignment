from django.db import transaction
from signals_demo.models import Book, Author, Log

print("\n--- Q1: Synchronous vs Asynchronous ---")
book = Book.objects.create(title="Django Book")
print("[Q1] After save executed\n")

print("\n--- Q2: Same Thread ---")
book = Book.objects.create(title="Thread Test")
print("[Q2] After save executed\n")

print("\n--- Q3: Same DB Transaction ---")
try:
    with transaction.atomic():
        Author.objects.create(name="Hydra")
        raise Exception("Force rollback")
except:
    pass

print("[Q3] Logs in DB:", list(Log.objects.all()))
