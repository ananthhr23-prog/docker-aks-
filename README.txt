Python Flask AKS Sample Application

Project files:
- app.py: Flask web application
- requirements.txt: Python dependencies
- Dockerfile: Docker image build instructions
- deployment.yaml: Kubernetes Deployment (namespace: dev)
- service.yaml: Kubernetes ClusterIP Service (namespace: dev)

Run locally:
1. Create/activate a Python virtual environment if desired.
2. pip install -r requirements.txt
3. python app.py
4. Open http://localhost:5000
   Health endpoint: http://localhost:5000/health
   API endpoint: http://localhost:5000/api

Build and run with Docker:
1. docker build -t raju-python-app:v1 .
2. docker run --rm -p 5000:5000 raju-python-app:v1

Before deploying to AKS:
- Push the image to your ACR.
- Replace raju-python-app:v1 in deployment.yaml with your full ACR image name.
- Ensure namespace dev exists: kubectl create namespace dev
- Apply: kubectl apply -f deployment.yaml
- Apply: kubectl apply -f service.yaml

Test from another Pod in namespace dev:
curl http://python-service:80/api

Note: The Flask development server is suitable for learning/testing. For production, use a production WSGI server such as Gunicorn.
