# Use a lightweight Python image
FROM python:3.11-slim

# Set working directory *inside the container*
WORKDIR /app

# Copy dependency list first (for caching efficiency)
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the project into the container
COPY . .

# Expose Streamlit’s default port
EXPOSE 8501

# Run the Streamlit app
CMD ["streamlit", "run", "app/DataAnalyser.py", "--server.port=8501", "--server.address=0.0.0.0"]

