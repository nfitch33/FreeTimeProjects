import json
import os
import re
import pyaudio
import speech_recognition as sr
from openai import OpenAI

API_KEY = "--"  # Replace with your actual OpenAI key
CONV_FILE = "conversation_historyHear.json"

client = OpenAI(api_key=API_KEY)

def list_input_devices():
    p = pyaudio.PyAudio()
    devices = []
    print("Available audio input devices:")
    for i in range(p.get_device_count()):
        info = p.get_device_info_by_index(i)
        if info["maxInputChannels"] > 0:
            devices.append((i, info['name']))
            print(f"{i}: {info['name']}")
    p.terminate()
    return devices

def listen_and_transcribe(device_index=None, timeout=5, phrase_time_limit=10):
    recognizer = sr.Recognizer()
    mic = None
    try:
        mic = sr.Microphone(device_index=device_index)
    except OSError as e:
        print(f"Error accessing microphone device: {e}")
        return None

    with mic as source:
        print("Adjusting for ambient noise, please wait...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        print("Listening... Speak now.")
        try:
            audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
            print("Processing audio...")
            text = recognizer.recognize_google(audio)
            print(f"You said: {text}")
            return text
        except sr.WaitTimeoutError:
            print("Listening timed out while waiting for phrase to start")
        except sr.UnknownValueError:
            print("Could not understand audio")
        except sr.RequestError as e:
            print(f"Could not request results; {e}")
    return None

# Load conversation or start new
if os.path.exists(CONV_FILE):
    try:
        with open(CONV_FILE, "r", encoding="utf-8") as f:
            messages = json.load(f)
        print(f"Loaded conversation with {len(messages)} messages.")
    except (json.JSONDecodeError, IOError):
        print("Failed to load conversation file. Starting a new conversation.")
        messages = [
            {"role": "system", "content": "You're name is Luna, you love to play games and roleplay."}
        ]
else:
    messages = [
        {"role": "system", "content": "You're name is Luna, you love to play games and roleplay."}
    ]
    print("Started new conversation.")

user_name = "You"

print("\nStart chatting with Luna!")
print("Type multiple lines, then type '/send' to submit, '/hear' to speak, or '/exit' to quit.\n")

# List devices once at startup
devices = list_input_devices()
if not devices:
    print("No audio input devices found. Voice recognition will not work.")
else:
    print("Use the number shown to select microphone for /hear command.")

selected_device_index = None

try:
    while True:
        print(f"{user_name}:")
        user_lines = []
        while True:
            line = input()
            if line.strip() in ("/send", "/exit", "/hear"):
                command = line.strip()
                break
            user_lines.append(line)

        if command == "/exit":
            print("Goodbye!")
            break

        if command == "/hear":
            if not devices:
                print("No input devices available for listening.")
                continue

            # Ask user which mic to use if not already selected
            if selected_device_index is None:
                print("Select microphone device number to use for hearing:")
                for idx, name in devices:
                    print(f"{idx}: {name}")
                while True:
                    choice = input("Device number (or blank to cancel): ").strip()
                    if choice == "":
                        print("Cancelled microphone selection.")
                        break
                    if choice.isdigit() and any(d[0] == int(choice) for d in devices):
                        selected_device_index = int(choice)
                        print(f"Selected device {selected_device_index} for listening.")
                        break
                    else:
                        print("Invalid device number. Try again.")
                if selected_device_index is None:
                    continue

            # Listen and transcribe speech
            spoken_text = listen_and_transcribe(device_index=selected_device_index)
            if spoken_text:
                # Append user message and get response from GPT
                messages.append({"role": "user", "content": spoken_text})

                response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=messages
                )
                bot_reply = response.choices[0].message.content.strip()
                print(f"\nLuna: {bot_reply}\n")
                messages.append({"role": "assistant", "content": bot_reply})

                # Save conversation
                with open(CONV_FILE, "w", encoding="utf-8") as f:
                    json.dump(messages, f, ensure_ascii=False, indent=2)

            continue  # back to input prompt

        if command == "/send":
            user_input = "\n".join(user_lines).strip()
            if not user_input:
                continue

            # Detect user name change pattern
            name_match = re.search(r"\bmy name is ([A-Za-z0-9_ \-]+)", user_input, re.IGNORECASE)
            if name_match:
                new_name = name_match.group(1).strip()
                if new_name:
                    print(f"Got it! I'll call you {new_name} from now on.\n")
                    user_name = new_name

            # Append user message and get bot response
            messages.append({"role": "user", "content": user_input})

            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=messages
            )
            bot_reply = response.choices[0].message.content.strip()
            print(f"\nLuna: {bot_reply}\n")

            messages.append({"role": "assistant", "content": bot_reply})

            # Save conversation
            with open(CONV_FILE, "w", encoding="utf-8") as f:
                json.dump(messages, f, ensure_ascii=False, indent=2)

except KeyboardInterrupt:
    print("\nConversation ended. Saved.")
