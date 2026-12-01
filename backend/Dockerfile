FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Collect admin/DRF static files into STATIC_ROOT for WhiteNoise. .env isn't in the
# image, so settings get a throwaway SECRET_KEY just for this build step.
RUN DJANGO_SECRET_KEY=collectstatic-only python manage.py collectstatic --noinput

EXPOSE 8000
CMD ["gunicorn", "jobguard.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "2"]