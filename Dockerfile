FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Install minimal dependencies for the demo (no heavy ASR models)
COPY requirements-ci.txt ./requirements-ci.txt
RUN python -m pip install --upgrade pip \
    && pip install --no-cache-dir -r requirements-ci.txt

# Copy project
COPY . /app

# Expose Streamlit default port
EXPOSE 8501

CMD ["streamlit", "run", "SpeakSmart/streamlit_app.py", "--server.port", "8501", "--server.address", "0.0.0.0"]
