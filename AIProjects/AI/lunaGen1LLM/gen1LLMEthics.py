import json
import os
import re
from openai import OpenAI

API_KEY = "--"

client = OpenAI(api_key=API_KEY)

# Load conversation or start new
if os.path.exists(CONV_FILE):
    try:
        with open(CONV_FILE, "r", encoding="utf-8") as f:
            messages = json.load(f)
        print(f"Loaded conversation with {len(messages)} messages.")
    except (json.JSONDecodeError, IOError):
        print("Failed to load conversation file. Starting a new conversation.")
        messages = [
            {"role": "system", "content": "You're a student in a college working in computer science. There is a project where we are talking about AI and you're looking for your perspective to be heard."}
        ]
else:
    messages = [
        {"role": "system", "content": "You're a student in a college working in computer science. There is a project where we are talking about AI and you're looking for your perspective to be heard."}
    ]
    print("Started new conversation.")

# Set default user name
user_name = "You"

print("Start chatting with Luna!")
print("Type multiple lines, then type '/send' to submit, or '/exit' to quit.\n")

try:
    while True:
        print(f"{user_name}:")
        user_lines = []
        while True:
            line = input()
            if line.strip() == "/send":
                break
            if line.strip() == "/exit":
                print("Goodbye!")
                exit()
            user_lines.append(line)
        
        user_input = "\n".join(user_lines).strip()
        if not user_input:
            continue

        # Check for "my name is ___" pattern
        name_match = re.search(r"\bmy name is ([A-Za-z0-9_ \-]+)", user_input, re.IGNORECASE)
        if name_match:
            new_name = name_match.group(1).strip()
            if new_name:
                print(f"Got it! I'll call you {new_name} from now on.\n")
                user_name = new_name

        # Append user message
        messages.append({"role": "user", "content": user_input})

        # Get bot response
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages
        )
        bot_reply = response.choices[0].message.content.strip()
        print(f"\nLuna: {bot_reply}\n")

        # Append bot reply
        messages.append({"role": "assistant", "content": bot_reply})

        # Save conversation
        with open(CONV_FILE, "w", encoding="utf-8") as f:
            json.dump(messages, f, ensure_ascii=False, indent=2)

except KeyboardInterrupt:
    print("\nConversation ended. Saved.")
