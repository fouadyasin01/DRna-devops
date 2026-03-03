# Use a lightweight Python base image
FROM python:3.11-slim

# Set the working directory inside the container
WORKDIR /app

# Copy dependency file first to leverage Docker layer caching
COPY requirements.txt .

# Install required Python packages without storing pip cache
RUN pip install --no-cache-dir -r requirements.txt

# Copy application source code into the container
COPY app.py .

# Document that the application listens on port 5000
EXPOSE 5000

# Default command to run the application
CMD ["python", "app.py"]