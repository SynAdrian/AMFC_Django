# AMFC Django

## PostgreSQL setup

Install PostgreSQL and create a database and user. Copy
`student_system/.env.example` to `student_system/.env`, then set the connection
values in that file:

```dotenv
POSTGRES_DB=student_information_db
POSTGRES_USER=django_user
POSTGRES_PASSWORD=your-postgres-password
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
```

Replace `your-postgres-password` with the password for your PostgreSQL user.
The `.env` file is local and ignored by Git; do not commit real credentials.
From the `student_system` directory, create the tables and start the app:

```powershell
python manage.py migrate
python manage.py runserver
```

Environment variables already set in the process take precedence over values
from `.env`. The SQLite database file is not used by this configuration.
`migrate` creates the schema; it does not transfer existing SQLite or backup
data.

## Render static files

Keep Render's Root Directory blank so it can access the repository-level
`requirements.txt`. Set the Build Command to:

```sh
pip install -r requirements.txt && python student_system/manage.py collectstatic --noinput
```

WhiteNoise serves the collected CSS and other static assets when `DEBUG` is
disabled.
