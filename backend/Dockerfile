FROM python:3.13-slim AS builder

RUN mkdir -p /app /app/staticfiles
 
WORKDIR /app
 
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1 
 
RUN pip install --upgrade pip 
 
COPY requirements.txt /app/
 
RUN apt-get update && apt-get install -y default-libmysqlclient-dev build-essential pkg-config

RUN pip install --no-cache-dir -r requirements.txt
 
FROM python:3.13-slim
 
RUN apt-get update && apt-get install -y libmariadb-dev libmariadb-dev-compat

RUN useradd -m -r appuser && \
   mkdir /app && \
   chown -R appuser:appuser /app
 
COPY --from=builder /usr/local/lib/python3.13/site-packages/ /usr/local/lib/python3.13/site-packages/
COPY --from=builder /usr/local/bin/ /usr/local/bin/
 
WORKDIR /app
 
COPY --chown=appuser:appuser . .
 
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1 
 
EXPOSE 8000

COPY /static/ /app/static/

COPY ./entrypoint.sh /usr/local/bin/entrypoint.sh

USER appuser

ENTRYPOINT [ "/usr/local/bin/entrypoint.sh" ]

CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "3", "onlineshop.wsgi:application"]
