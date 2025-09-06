# Django Signals Assignment

This repo contains solutions to the internship assignment:

## 1. Django Signals:


### Q1: Synchronous or Asynchronous 
    
__Answer__:
Django signals are synchronous by default. The receiver is executed in the same thread as the sender and blocks until it finishes. 
<br>

### Q2: Same Thread?

__Answer__:
Yes, signals run in the same thread as the code that triggered them.

<br>

### Q3: Same DB Transaction?

__Answer__:
Yes, signals run inside the same transaction as the sender. If the transaction is rolled back, changes made inside the signal handler are also rolled back.

<br>

## 2. Python Custom Class:
   - Rectangle class with iteration support. Implemented in [`./rectangle.py`](./rectangle.py).

<br>

## How to Run

```bash
git clone https://github.com/hail0hydra/accuknox-assignment.git
cd accuknox-assignment

# Create virtual env (recommended)
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py makemigrations signals_demo
python manage.py migrate

# Run examples
python manage.py shell < signals_demo/tests.py
```
