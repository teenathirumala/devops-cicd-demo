# Use a slim Python base image
FROM python:3.11-slim


# Prevents Python from writing .pyc files & enables unbuffered logs
ENV PYTHONDONTWRITEBYTECODE=1 \
PYTHONUNBUFFERED=1


WORKDIR /app


# System deps for building some wheels
RUN apt-get update && apt-get install -y --no-install-recommends \
build-essential \
default-libmysqlclient-dev \
pkg-config \
&& rm -rf /var/lib/apt/lists/*


COPY app/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r requirements.txt


COPY app/ /app/


# Gunicorn for prod-like serving (works locally too)
EXPOSE 5000
CMD ["gunicorn", "-b", "0.0.0.0:5000", "app:app"]