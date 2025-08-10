# KittenTTS Web Interface

A simple web interface for KittenTTS that allows you to enter text and generate speech audio with various voice options.

## Features

- Text-to-speech synthesis using KittenTTS
- Multiple voice options (male/female variants)
- Audio playback in browser
- Download generated audio files
- Dockerized for easy deployment

## Quick Start

1. Build and run with Docker Compose:
```bash
docker-compose up --build
```

2. Open your browser to http://localhost:5000

3. Enter text, select a voice, and generate speech!

## Manual Docker Build

```bash
docker build -t kittentts-web .
docker run -p 5000:5000 kittentts-web
```

## Available Voices

- Voice 2 (Male/Female)
- Voice 3 (Male/Female) 
- Voice 4 (Male/Female)
- Voice 5 (Male/Female)

## Requirements

- Docker and Docker Compose
- No Python installation needed on host machine