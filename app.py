import os
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from agents.tutor_agent import TutorAgent
from mcp_resources.tools.content_fetcher import fetch_wikipedia_summary
from mcp_resources.tools.progress_tracker import update_progress
from mcp_resources.tools.quiz_generator import generate_quiz_question
from dotenv import load_dotenv

# Load environment variables
env_path = os.path.join(os.path.dirname(__file__), '.env')
if os.path.exists(env_path):
    load_dotenv(env_path)

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend

# Tutor agent instance
tutor = TutorAgent()

# Serve frontend
@app.route("/", defaults={"path": ""})
@app.route("/<path:path>")
def serve_frontend(path):
    if path != "" and os.path.exists(f"frontend/{path}"):
        return send_from_directory("frontend", path)
    else:
        return send_from_directory("frontend", "index.html")

# API endpoint
@app.route("/api/ask", methods=["POST"])
def ask():
    data = request.get_json()
    question = data.get("question", "")
    student_id = data.get("student_id", "unknown")

    # Determine topic
    topic = question.split("about")[-1].strip() if "about" in question else question.strip()
    topic = topic.replace("What is", "").replace("Explain", "").replace("?", "").strip()
    if not topic:
        topic = "General Knowledge"

    # Fetch context and generate answer
    context_material = fetch_wikipedia_summary(topic)
    answer = tutor.generate_explanation(question, context_material)

    # Update progress
    update_progress(student_id, topic)

    # Generate quiz
    quiz_question = generate_quiz_question(topic)

    return jsonify({
        "answer": answer,
        "quiz_question": quiz_question
    })

# Health check (optional, different route)
@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "EduMCP Backend is running!"})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    print(f"Starting EduMCP backend on port {port} ...")
    app.run(host='0.0.0.0', port=port)
