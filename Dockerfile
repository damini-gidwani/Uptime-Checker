# Use official lightweight Python image
FROM python:3.12-slim

# Set working directory inside container
WORKDIR /app

# Copy dependency file
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY check.py .
COPY sites.txt .

# Create results directory
RUN mkdir -p results

# Run the uptime checker
ENTRYPOINT ["python", "check.py"]
