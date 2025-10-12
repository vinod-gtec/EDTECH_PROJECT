import json
import os

DATA_PATH = os.path.join(os.path.dirname(__file__), '..', '..', 'database', 'student_data.json')

def update_progress(student_id, topic):
    """
    Updates student progress by adding the learned topic to their record.
    This simulates an MCP tool for progress tracking.
    """
    try:
        # Ensure the directory exists
        os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)

        if os.path.exists(DATA_PATH):
            with open(DATA_PATH, 'r') as f:
                data = json.load(f)
        else:
            data = {}

        if student_id not in data:
            data[student_id] = {"topics_learned": []}

        if topic not in data[student_id]["topics_learned"]:
            data[student_id]["topics_learned"].append(topic)

        with open(DATA_PATH, 'w') as f:
            json.dump(data, f, indent=2)

        return f"Progress updated for {student_id}: {topic}"
    except Exception as e:
        return f"Error updating progress: {str(e)}"

def get_student_progress(student_id):
    """
    Retrieves the learning progress for a specific student.
    """
    try:
        if os.path.exists(DATA_PATH):
            with open(DATA_PATH, 'r') as f:
                data = json.load(f)
            return data.get(student_id, {"topics_learned": []})
        else:
            return {"topics_learned": []}
    except Exception as e:
        return {"topics_learned": [], "error": str(e)}
