import argparse
import json
import os
import sys

try:
    import openai
except ImportError:
    openai = None

def load_trends(filepath: str) -> list:
    try:
        with open(filepath, 'r') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading trends: {e}")
        sys.exit(1)

def generate_social_post(trends: list, persona: str) -> str:
    if not openai:
        return "Mock Post: We love open source models! #OpenSource #AI [Requires OpenAI API]"
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "Mock Post: We love open source models! #OpenSource #AI [Requires OPENAI_API_KEY]"

    openai.api_key = api_key
    
    trends_text = json.dumps(trends, indent=2)
    
    sys_prompt = """You are a highly skilled Social Media Manager.
Your job is to look at the list of current trends and write a single, highly engaging social media post (e.g., for Twitter or LinkedIn).
Rules:
1. Select ONLY ONE trend that best aligns with the provided Brand Persona.
2. Ignore irrelevant, controversial, or brand-unsafe trends.
3. Write a catchy, professional, yet engaging post.
4. Include 2-3 relevant hashtags.
5. Return ONLY the text of the post.
"""
    user_prompt = f"Brand Persona: {persona}\n\nCurrent Trends:\n{trends_text}"
    
    try:
        completion = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": sys_prompt},
                {"role": "user", "content": user_prompt}
            ],
            max_tokens=150
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        return f"AI Error: {e}"

def main():
    parser = argparse.ArgumentParser(description="Smart Social Poster Agent")
    parser.add_argument("--trends", type=str, required=True, help="Path to JSON file with trends")
    parser.add_argument("--persona", type=str, required=True, help="Description of the brand persona")
    args = parser.parse_args()

    print(f"[*] Loading trends from {args.trends}...")
    trends_data = load_trends(args.trends)
    
    print(f"[*] Brand Persona: '{args.persona}'")
    print("[*] Agent is analyzing trends and drafting a post...\n")
    
    post = generate_social_post(trends_data, args.persona)
    
    print("==================================================")
    print("               GENERATED SOCIAL POST")
    print("==================================================")
    print(post)
    print("==================================================")

if __name__ == "__main__":
    main()
