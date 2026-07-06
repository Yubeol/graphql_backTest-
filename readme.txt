pip install -r requirements.txt
docker-compose up -d
uvicorn main:app --reload