import whisper

# Load the Whisper model
model = whisper.load_model("base")

# Transcribe the audio file
result = model.transcribe("audio/test.mp3", fp16=False)

# Get the transcribed text
text = result["text"]

# Display the transcription
print("\n--- TRANSCRIPTION ---\n")
print(text)

# Save transcription to a text file
with open("output/transcription.txt", "w", encoding="utf-8") as file:
    file.write(text)

print("\nTranscription saved to output/transcription.txt")