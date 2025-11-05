# Stage 1: Build environment
FROM python:3.11-slim as builder

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Make startup script executable
RUN chmod +x startup.sh

# Stage 2: Create the production image
FROM python:3.11-slim

WORKDIR /app

# Create a non-root user
RUN useradd -ms /bin/bash appuser
USER appuser

COPY --from=builder /app .

# Expose the port the app runs on
EXPOSE 8000

# Run the application using the startup script
CMD ["./startup.sh"]
