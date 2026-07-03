# Friends Multi-Agent System 🍕

A LangGraph-based multi-agent system featuring Joey, Monica, and Chandler from Friends. Watch as Joey tries to find food that Monica will accept, with Chandler providing sarcastic commentary along the way!

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 18+ and npm
- Google Cloud SDK (`gcloud`)
- Docker (optional, for containerized run)
- Google API Key for Gemini (get one at [Google AI Studio](https://makersuite.google.com/app/apikey))
- Firebase project for authentication

### Installation

1. **Clone and navigate to the project:**
   ```bash
   git clone <repo-url>
   cd friends-multi-agent
   ```

2. **Set up the Backend:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\\Scripts\\activate
   pip install -r requirements.txt
   ```
   Create a `.env` file in the root:
   ```bash
   GOOGLE_API_KEY=your_google_api_key_here
   ```

3. **Set up the Frontend:**
   ```bash
   cd frontend
   npm install
   ```
   Create a `frontend/.env.local` file with your Firebase config:
   ```bash
   NEXT_PUBLIC_FIREBASE_API_KEY=...
   NEXT_PUBLIC_FIREBASE_AUTH_DOMAIN=...
   NEXT_PUBLIC_FIREBASE_PROJECT_ID=...
   NEXT_PUBLIC_FIREBASE_STORAGE_BUCKET=...
   NEXT_PUBLIC_FIREBASE_MESSAGING_SENDER_ID=...
   NEXT_PUBLIC_FIREBASE_APP_ID=...
   ```

### 💻 Running Locally

You need to run both the backend and frontend simultaneously in separate terminals.

1. **Start the FastAPI Backend (Terminal 1):**
   ```bash
   # From project root
   source venv/bin/activate
   python api/server.py
   ```
   *The backend runs on `http://localhost:8000`*

2. **Start the Next.js Frontend (Terminal 2):**
   ```bash
   # From frontend/ directory
   cd frontend
   npm run dev
   ```
   *The frontend runs on `http://localhost:3000`*

3. **Access the App:**
   Open `http://localhost:3000` in your browser.

---

### 🐳 Running with Docker

You can build and run the entire application (Frontend + Backend) in a single container.

1. **Build the Image:**
   ```bash
   # From project root
   docker build \
     --build-arg NEXT_PUBLIC_FIREBASE_API_KEY=your_key \
     --build-arg NEXT_PUBLIC_FIREBASE_AUTH_DOMAIN=your_domain \
     --build-arg NEXT_PUBLIC_FIREBASE_PROJECT_ID=your_id \
     --build-arg NEXT_PUBLIC_FIREBASE_STORAGE_BUCKET=your_bucket \
     --build-arg NEXT_PUBLIC_FIREBASE_MESSAGING_SENDER_ID=your_sender \
     --build-arg NEXT_PUBLIC_FIREBASE_APP_ID=your_app_id \
     -t friends-app .
   ```
   *Note: You must pass the Firebase variables as build args for the Next.js build.*

2. **Run the Container:**
   ```bash
   docker run -p 8080:8080 --env GOOGLE_API_KEY=your_gemini_key friends-app
   ```
   *Visit `http://localhost:8080`*

---

### ☁️ Deploying to Google Cloud Run

The application is configured to deploy as a single service using Google Cloud Build and Artifact Registry.

1. **Configure Cloud Build:**
   Ensure you have the `cloudbuild.yaml` file in the root.

2. **Submit the Build & Deploy:**
   Run the following command (replace placeholders with your actual values):

   ```bash
   gcloud builds submit --config cloudbuild.yaml \
     --project your-project-id \
     --substitutions _GOOGLE_API_KEY=your_gemini_key,\
   _NEXT_PUBLIC_FIREBASE_API_KEY=your_firebase_key,\
   _NEXT_PUBLIC_FIREBASE_AUTH_DOMAIN=your_firebase_domain,\
   _NEXT_PUBLIC_FIREBASE_PROJECT_ID=your_firebase_project_id,\
   _NEXT_PUBLIC_FIREBASE_STORAGE_BUCKET=your_firebase_bucket,\
   _NEXT_PUBLIC_FIREBASE_MESSAGING_SENDER_ID=your_sender_id,\
   _NEXT_PUBLIC_FIREBASE_APP_ID=your_app_id
   ```

3. **Finalize Firebase Config:**
   Once deployed, copy the Cloud Run service URL (e.g., `https://friends-app-xyz.run.app`) and add it to your **Authorized Domains** in the Firebase Console (Authentication > Settings > Authorized domains).

---

## 🏗️ Architecture

### Project Structure
```
friends-multi-agent/
├── agents/              # Agent prompts (Joey, Monica, Chandler)
├── api/                 # FastAPI backend server
│   └── server.py        # API endpoints
├── frontend/            # Next.js Frontend Application
│   ├── src/app/         # App Router pages
│   ├── src/components/  # React components (AuthGuard, etc.)
│   └── src/lib/         # Firebase configuration
├── graph/               # LangGraph definition
├── llm/                 # Gemini integration
├── Dockerfile           # Unified container configuration
├── cloudbuild.yaml      # Cloud Run deployment config
└── main.py              # CLI entry point
```

### Agent Workflow
1. **Joey**: Suggests food.
2. **Monica**: Validates suggestion (rejects if too generic).
3. **Chandler**: Sarcastic commentary.
4. **Loop**: Continues until Monica accepts or 5 attempts are reached.

## 📝 License
This project is for educational/demonstration purposes.

## 🙏 Acknowledgments
- Built with [LangGraph](https://github.com/langchain-ai/langgraph)
- Powered by [Google Gemini](https://deepmind.google/technologies/gemini/)
