import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from agents.tutor_agent import TutorAgent
from mcp_resources.tools.content_fetcher import fetch_wikipedia_summary
from mcp_resources.tools.progress_tracker import update_progress
from mcp_resources.tools.quiz_generator import generate_quiz_question

from dotenv import load_dotenv
import os

load_dotenv(os.path.join(os.path.dirname(__file__), '.env'))

app = Flask(__name__)


# Load environment variables
env_path = os.path.join(os.path.dirname(__file__), '.env')
if os.path.exists(env_path):
    load_dotenv(env_path)

from flask import send_from_directory
import os

@app.route("/", defaults={"path": ""})
@app.route("/<path:path>")
def serve_frontend(path):
    if path != "" and os.path.exists(f"frontend/{path}"):
        return send_from_directory("frontend", path)
    else:
        return send_from_directory("frontend", "index.html")


CORS(app)  # Enable CORS for frontend

# Tutor agent instance
tutor = TutorAgent()

@app.route("/api/ask", methods=["POST"])
def ask():
    data = request.get_json()
    question = data.get("question", "")
    student_id = data.get("student_id", "unknown")

    # Determine topic (simple heuristic: first noun phrase, fallback to whole question)
    topic = question.split("about")[-1].strip() if "about" in question else question.strip()
    topic = topic.replace("What is", "").replace("Explain", "").replace("?", "").strip()
    if not topic:
        topic = "General Knowledge"

    # 1. Fetch context from Wikipedia
    context_material = fetch_wikipedia_summary(topic)

    # 2. Get AI's answer from LLM
    answer = tutor.generate_explanation(question, context_material)

    # 3. Update student progress
    update_progress(student_id, topic)

    # 4. Generate quiz
    quiz_question = generate_quiz_question(topic)

    return jsonify({
        "answer": answer,
        "quiz_question": quiz_question
    })

@app.route("/", methods=["GET"])
def health():
    return jsonify({"status": "EduMCP Backend is running!"})

if __name__ == "__main__":
    import webbrowser
    port = 5000
    url = f"http://127.0.0.1:{port}"
    print(f"Starting EduMCP backend at {url} ...")
    webbrowser.open(url)  # automatically open frontend in default browser
    app.run(host='0.0.0.0', port=port, debug=True)

