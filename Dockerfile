# 1. Use official lightweight Python image
FROM python:3.12-slim

# 2. Set working directory inside the container
WORKDIR /app

# 3. Copy requirements and install libraries
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copy all project files (main.py, salary_model.pkl, etc.)
COPY . .

# 5. Expose port 8000 for FastAPI
EXPOSE 8000

# 6. Command to start the FastAPI server
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
