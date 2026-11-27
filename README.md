# AI Speech-to-Text Transcription System

## Overview

This project is a simple AI-based speech-to-text system that converts audio recordings into text using OpenAI Whisper.

## Features

- Converts audio recordings into text
- Uses the Whisper speech recognition model
- Displays the generated transcription
- Saves the transcription as a text file

## Technologies Used

- Python
- OpenAI Whisper
- FFmpeg
- Git/GitHub

## Project Structure

speech_to_text_ai/
audio/
output/
transcribe.py
requirements.txt
.gitignore
README.md

## How It Works

1. An audio file is provided as input.
2. Whisper processes the audio.
3. Speech is converted into text.
4. The transcription is displayed.
5. The transcription is saved as a `.txt` file.

## How to Run

Install the required dependencies:

```bash
pip install -r requirements.txt

## run the program

python transcribe.py

## Sample Input

The repository includes a sample AI-generated audio file used to demonstrate the speech-to-text functionality.

## Sample Output

The system successfully converts spoken audio into text and saves the generated transcription.

## Future Improvements
Support multiple audio formats
Add a graphical/web interface
Add language selection
Add timestamped transcription

---

# Step 5 — Test everything one final time

Run:

```powershell
python transcribe.py
