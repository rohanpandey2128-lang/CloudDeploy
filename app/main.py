from fastapi import FastAPI

app = FastAPI(
    title="CloudDeploy",
    description="AWS DevOps Deployment Platform",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to CloudDeploy!",
        "status": "Application is running",
        "project": "AWS DevOps Deployment Platform"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "CloudDeploy"
    }