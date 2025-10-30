Little Lemon - Django REST API (peer-graded assignment)
API paths to test (example):
/api/menu/            GET, POST, PUT, DELETE (Menu items)
/api/bookings/        GET (list requires auth), POST (create booking requires auth)
/api/registration/    POST (username, password)
/api/token-auth/      POST (username, password) => returns token
Notes:
- By default uses SQLite. To use MySQL, set env vars: MYSQL_NAME, MYSQL_USER, MYSQL_PASSWORD, MYSQL_HOST, MYSQL_PORT
- Commands to run locally:
  python -m venv venv
  source venv/bin/activate  # or venv\Scripts\activate on Windows
  pip install -r requirements.txt
  python manage.py migrate
  python manage.py createsuperuser  # optional
  python manage.py runserver
