import argparse
import json
import os
import sys

try:
    import openai
except ImportError:
    openai = None

MEMORY_FILE = os.path.join(os.path.dirname(__file__), '../memory.json')

def load_memory() -> list:
    if not os.path.exists(MEMORY_FILE):
        return []
    try:
        with open(MEMORY_FILE, 'r') as f:
            return json.load(f)
    except Exception:
        return []

def save_memory(memory: list):
    try:
        with open(MEMORY_FILE, 'w') as f:
            json.dump(memory, f, indent=2)
    except Exception as e:
        print(f"Error saving memory: {e}")

def learn_fact(fact: str):
    memory = load_memory()
    memory.append(fact)
    save_memory(memory)
    print(f"[+] Learned new fact: '{fact}'")

def ask_question(question: str) -> str:
    if not openai:
        return "Mock QA: The project is called Apollo. [Requires openai]"
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "Mock QA: The project is called Apollo. [Requires OPENAI_API_KEY]"

    openai.api_key = api_key
    
    memory = load_memory()
    context = "\n".join(f"- {fact}" for fact in memory)
    
    sys_prompt = """You are an intelligent Memory-Augmented QA Agent.
Use the provided 'Memory Context' to answer the user's question accurately.
If the answer cannot be found in the memory, state clearly that you do not know."""
    
    user_prompt = f"Memory Context:\n{context}\n\nQuestion: {question}"
    
    try:
        completion = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": sys_prompt},
                {"role": "user", "content": user_prompt}
            ],
            max_tokens=200
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        return f"AI Error: {e}"

def main():
    parser = argparse.ArgumentParser(description="Memory-Augmented QA Agent")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--learn", type=str, help="A new fact to teach the agent")
    group.add_argument("--ask", type=str, help="A question to ask the agent based on its memory")
    args = parser.parse_args()

    if args.learn:
        learn_fact(args.learn)
    elif args.ask:
        print(f"[*] Querying memory for: '{args.ask}'\n")
        answer = ask_question(args.ask)
        print("==================================================")
        print("                 AGENT RESPONSE")
        print("==================================================")
        print(answer)

if __name__ == "__main__":
    main()
