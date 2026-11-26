FROM python:3.12-slim
WORKDIR /course
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY apps ./apps
COPY 11-mcp-and-a2a/code/mcp_and_a2a.py ./11-mcp-and-a2a/code/mcp_and_a2a.py
EXPOSE 8000
CMD ["adk", "api_server", "--host", "0.0.0.0", "--port", "8000", "apps"]
