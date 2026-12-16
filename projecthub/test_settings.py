from .settings import *

# Tests use a temporary SQLite database, not the XAMPP database.
DATABASES = {'default': {'ENGINE': 'django.db.backends.sqlite3', 'NAME': ':memory:'}}
