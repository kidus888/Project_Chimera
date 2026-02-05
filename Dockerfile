FROM python:3.11-slim

WORKDIR /app

# Minimal environment for running tests
RUN python -m pip install --upgrade pip setuptools
RUN python -m pip install pytest

# Copy project
COPY . /app

CMD ["pytest", "-q"]
FROM python:3.11-slim

WORKDIR /app

# Ensure the application root is on PYTHONPATH so local packages are importable
ENV PYTHONPATH=/app

# Copy project files
COPY . .

# Install runtime tooling and test runner
RUN pip install --no-cache-dir uv pytest
RUN uv sync || true

# Run tests by default in CI; PYTHONPATH is set by ENV above
CMD ["pytest", "-q"]
