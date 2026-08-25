FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PYTHONPATH=/app/src

WORKDIR /app

RUN groupadd --system --gid 10001 app \
    && useradd --system --uid 10001 --gid 10001 --create-home app

RUN pip install --no-cache-dir \
    "mcp[cli]==1.16.0" \
    "pydantic-settings>=2.0,<3.0" \
    "requests==2.32.5"

COPY src ./src

USER app:app

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD python -c "import socket; s = socket.create_connection(('127.0.0.1', 8000), 3); s.close()"

CMD ["python", "-u", "src/server.py"]
