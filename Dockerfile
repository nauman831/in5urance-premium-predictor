#Base image
FROM python:3.10

# Work Dir
WORKDIR /app

# Copy rest of the code
COPY . /app

# Copy requirements and install dependencies
RUN pip install -r requirements.txt

# Expose Port
EXPOSE 8000 8501

# Command to run FastApi
CMD ["sh", "start.sh"]