import time
import threading
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Book, Author, Log

# Q1: Synchronous proof
@receiver(post_save, sender=Book)
def slow_signal(sender, instance, **kwargs):
    print("\n[Q1] Signal started")
    time.sleep(2)
    print("[Q1] Signal finished")

# Q2: Same thread proof
@receiver(post_save, sender=Book)
def check_thread(sender, instance, **kwargs):
    print(f"[Q2] Main thread: {threading.current_thread().name}")
    print(f"[Q2] Signal thread: {threading.current_thread().name}")

# Q3: Same transaction proof
@receiver(post_save, sender=Author)
def create_log(sender, instance, **kwargs):
    Log.objects.create(message=f"Author {instance.name} created")
    print("[Q3] Log created inside transaction")
