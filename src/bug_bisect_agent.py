import argparse
import json
import os
import sys

try:
    import openai
except ImportError:
    openai = None

def load_git_log(filepath: str) -> list:
    try:
        with open(filepath, 'r') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading git log JSON: {e}")
        sys.exit(1)

def locate_bug(git_log: list, bug_description: str) -> str:
    if not openai:
        return "Mock Bisect: Commit e5f6g7h8 seems suspicious because it alters db.py but doesn't return the connection. [Requires openai]"
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "Mock Bisect: Commit e5f6g7h8 seems suspicious. [Requires OPENAI_API_KEY]"

    openai.api_key = api_key
    
    log_text = json.dumps(git_log, indent=2)
    
    sys_prompt = """You are a Principal Software Engineer debugging a critical issue.
I will provide a description of a bug, and a JSON array representing a git log with code diffs.
Your job is to identify exactly which commit (by hash) introduced the bug.
Provide your answer in this format:
CULPRIT HASH: [hash]
EXPLANATION: [detailed reasoning explaining why the code changes in this commit caused the bug]
"""
    
    user_prompt = f"Bug Description: {bug_description}\n\nGit Log:\n{log_text}"
    
    try:
        completion = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": sys_prompt},
                {"role": "user", "content": user_prompt}
            ],
            max_tokens=300
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        return f"AI Error: {e}"

def main():
    parser = argparse.ArgumentParser(description="Autonomous Bug Bisect Agent")
    parser.add_argument("--log", type=str, required=True, help="Path to JSON file simulating git log -p")
    parser.add_argument("--bug", type=str, required=True, help="Description of the bug or anomaly")
    args = parser.parse_args()

    print(f"[*] Loading git log from {args.log}...")
    git_log = load_git_log(args.log)
    
    print(f"[*] Bug Description: '{args.bug}'")
    print("[*] Agent is analyzing commit diffs...\n")
    
    result = locate_bug(git_log, args.bug)
    
    print("==================================================")
    print("               BISECT RESULT")
    print("==================================================")
    print(result)

if __name__ == "__main__":
    main()
