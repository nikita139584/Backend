# Backend: MySQL in Docker + Django REST Framework

## 1. Database (MySQL)

```
cp .env.example .env        # then edit .env and set your own passwords
docker compose up -d
docker ps
docker logs db
```

Backend connects to host `db`, port `3306` inside the `appnet` network.
Do not expose port 3306 to the internet.

## 2. Python libraries on the virtual machine

```
sudo apt update
sudo apt install -y python3-venv python3-dev build-essential pkg-config default-libmysqlclient-dev
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## 3. Django settings

Use `settings_db_snippet.py` as the `DATABASES` block in `settings.py`.

```
python manage.py migrate
python manage.py runserver 0.0.0.0:8000
```
