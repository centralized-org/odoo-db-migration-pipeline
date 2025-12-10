FROM python:3.10-slim

# Install system deps needed for psycopg2 and Odoo scripts
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    git \
    libpq-dev \
    gcc \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY migration/requirements.txt /app/requirements.txt
RUN pip install --upgrade pip && pip install -r /app/requirements.txt

# Copy migration files & odoo binary (you must populate odoo-bin path or replace with your Odoo binary)
COPY migration /app/migration
COPY odoo-bin /app/odoo-bin
COPY migration/odoo.conf /app/odoo.conf

RUN chmod +x /app/odoo-bin

# Default command runs migration wrapper
CMD ["python", "migration/run_migration.py"]
