import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from summarizer import generate_standup

print("\n⏳ Generating your standup...\n")
result = generate_standup()
print("=" * 50)
print("📋 YOUR STANDUP FOR TODAY")
print("=" * 50)
print(result)
print("=" * 50)