# Use a small official Python image
FROM python:3.11-slim

# Set the working folder inside the container
WORKDIR /app

# Copy the requirements file first
COPY requirements.txt .

# Install Python packages
RUN pip install --no-cache-dir -r requirements.txt

# Copy the whole project into the container
COPY . .

# Run the Python script when the container starts
CMD ["python", "-m", "app.main"]