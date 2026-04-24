import os, sys
sys.path.append(os.path.dirname(__file__))
from dotenv import load_dotenv
from groq import Groq
from aggregator import aggregate

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def build_prompt(data):
    commands = "\n".join([f"  {count}x {cmd}" for cmd, count in data["top_commands"]])
    files = "\n".join([f"  {f}" for f in data["files_edited"]])
    commits = "\n".join([f"  {detail}" for _, _, detail in data["git_commits"]])

    return f"""
You are a helpful assistant that writes developer standup reports.
Based on the activity below, write a clean, professional standup summary.
Be specific, concise, and human-sounding. Use bullet points.

=== TERMINAL COMMANDS RUN TODAY ===
{commands or "None recorded"}

=== FILES EDITED TODAY ===
{files or "None recorded"}

=== GIT COMMITS TODAY ===
{commits or "None recorded"}

Write the standup now:
"""

def generate_standup():
    data = aggregate()
    prompt = build_prompt(data)
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=1000
    )
    return response.choices[0].message.content

def get_raw_data():
    return aggregate()

if __name__ == "__main__":
    print(generate_standup())