from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
import sys, os

sys.path.append(os.path.dirname(__file__))
from summarizer import generate_standup
from db.database import init_db, fetch_todays_events

app = Flask(__name__, static_folder="ui")
CORS(app)

@app.route("/")
def index():
    return send_from_directory("ui", "index.html")

@app.route("/api/standup", methods=["GET"])
def standup():
    try:
        result = generate_standup()
        return jsonify({"success": True, "standup": result})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/stats", methods=["GET"])
def stats():
    try:
        data = fetch_todays_events()
        return jsonify({
            "success": True,
            "shell_count": len(data["shell"]),
            "files_count": len(set(row[0] for row in data["files"])),
            "git_count": len(data["git"]),
            "recent_commands": [row[0] for row in data["shell"][-5:]],
            "recent_files": list(set(row[0] for row in data["files"]))[-5:],
            "recent_commits": [row[2] for row in data["git"][-3:]]
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

if __name__ == "__main__":
    print("\n🚀 Standup AI running at: http://localhost:5000\n")
    app.run(debug=False, port=5000)