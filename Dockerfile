FROM python:3.13.9-alpine3.22

WORKDIR /app

RUN apk add gcc python3-dev musl-dev linux-headers

COPY . .
# Create Virtual Environment
RUN python3 -m venv .venv

RUN ls -lah
# Mengaktifkan Virtual Environment
RUN source .venv/bin/activate

# Install Dependencies
RUN pip install --upgrade pip 
RUN pip install -r requirements.txt 

EXPOSE 8089
# Run Stress Test
CMD ["locust", "-f", "locustfile.py", "--host=https://www.youtube.com"]