from voice.background import BackgroundVoice


def on_wake():
    print("[TEST] WAKE CALLBACK")


def on_command(command):
    print("[TEST] COMMAND CALLBACK:")
    print(command)


def on_transcript(text):
    print("[TEST] TRANSCRIPT:")
    print(text)


voice = BackgroundVoice(
    on_wake=on_wake,
    on_command=on_command,
    on_transcript=on_transcript,
)

print("======================================")
print("JARVIS BACKGROUND VOICE TEST")
print("======================================")
print("Say: Hello Jarvis")
print("Press Ctrl+C to stop.")
print()

voice.start()

try:
    while True:
        pass

except KeyboardInterrupt:
    print()
    print("[TEST] Stopping...")

    voice.stop()

    print("[TEST] Done.")