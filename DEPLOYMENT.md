# Friends Multi-Agent System: Quick Start

Your application is now successfully deployed to Google Cloud Run!

## 🚀 Live Access
- **Service URL**: [https://friends-multi-agent-389078847528.us-central1.run.app](https://friends-multi-agent-389078847528.us-central1.run.app)
- **UI**: Visit the root URL to interact with the system via the web interface.

## 🛠 Features
- **FastAPI Backend**: Handles incoming requests and orchestrates the multi-agent graph.
- **Web UI**: A simple interface to trigger the agents and view their progress.
- **LangChain Integration**: Powered by LangSmith for tracing and Google Gemini for agent logic.

## 📦 Deployment Details
- **Platform**: Google Cloud Run
- **Project**: `friends-multi-agent-project`
- **Region**: `us-central1`
- **Auto-scaled**: The service scales to zero when not in use to save costs.

## � Step-by-Step Deployment Guide

### 1. Enable Required APIs
Ensure the necessary Google Cloud services are enabled:
```bash
gcloud services enable \
  run.googleapis.com \
  artifactregistry.googleapis.com \
  cloudbuild.googleapis.com
```

### 2. Configure IAM Permissions
The default Compute Engine service account requires permissions to build and store the container image:
- **Service Account**: `389078847528-compute@developer.gserviceaccount.com`
- **Roles Added**: `roles/storage.admin`, `roles/artifactregistry.admin`

Run these commands to apply the permissions:
```bash
# Allow Cloud Build to access storage for source uploads
gcloud projects add-iam-policy-binding friends-multi-agent-project \
  --member="serviceAccount:389078847528-compute@developer.gserviceaccount.com" \
  --role="roles/storage.admin"

# Allow Cloud Build to push images to Artifact Registry
gcloud projects add-iam-policy-binding friends-multi-agent-project \
  --member="serviceAccount:389078847528-compute@developer.gserviceaccount.com" \
  --role="roles/artifactregistry.admin"
```

### 3. Deploy to Cloud Run
Deploy the application from source. This command builds the image and deploys it in one step:
```bash
gcloud run deploy friends-multi-agent \
  --source . \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars "LANGSMITH_TRACING=true,LANGSMITH_ENDPOINT=https://api.smith.langchain.com,LANGSMITH_API_KEY=your_api_key,LANGSMITH_PROJECT=friend-multi-agent,GOOGLE_API_KEY=your_google_api_key"
```

## �🔗 Related Resources
- [Full Resource List](file:///Users/garric/.gemini/antigravity/brain/55a07c14-2e0d-4f6c-9068-3319e161368a/deployed_resources.md)
- [Deployment Walkthrough](file:///Users/garric/.gemini/antigravity/brain/55a07c14-2e0d-4f6c-9068-3319e161368a/walkthrough.md)
