from flask import Flask, render_template, request, send_file
from kittentts import KittenTTS
import soundfile as sf
import io
import os
import tempfile
from werkzeug.utils import secure_filename

app = Flask(__name__)

# Initialize KittenTTS model
tts_model = None

def get_tts_model():
    global tts_model
    if tts_model is None:
        tts_model = KittenTTS("KittenML/kitten-tts-nano-0.1")
    return tts_model

VOICES = [
    'expr-voice-2-m',
    'expr-voice-2-f', 
    'expr-voice-3-m',
    'expr-voice-3-f',
    'expr-voice-4-m',
    'expr-voice-4-f',
    'expr-voice-5-m',
    'expr-voice-5-f'
]

@app.route('/')
def index():
    return render_template('index.html', voices=VOICES)

@app.route('/synthesize', methods=['POST'])
def synthesize():
    text = request.form.get('text', '').strip()
    voice = request.form.get('voice', 'expr-voice-2-f')
    
    if not text:
        return "Error: No text provided", 400
    
    if voice not in VOICES:
        return "Error: Invalid voice selection", 400
    
    try:
        # Generate audio
        model = get_tts_model()
        audio = model.generate(text, voice=voice)
        
        # Create temporary file
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.wav')
        sf.write(temp_file.name, audio, 24000)
        temp_file.close()
        
        # Return audio file
        return send_file(
            temp_file.name,
            as_attachment=True,
            download_name='synthesized_audio.wav',
            mimetype='audio/wav'
        )
        
    except Exception as e:
        return f"Error generating audio: {str(e)}", 500
    finally:
        # Cleanup temp file after a delay
        if 'temp_file' in locals():
            try:
                os.unlink(temp_file.name)
            except:
                pass

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)