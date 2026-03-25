import speech_recognition as sr
import streamlit as st
import numpy as np
import io
import tempfile
import os

def get_speech_text():
    """
    Capture speech and convert to text using Google Speech Recognition
    Uses Streamlit's audio input to avoid PyAudio dependency
    """
    r = sr.Recognizer()
    r.energy_threshold = 4000  # Adjust sensitivity

    try:
        # Use Streamlit's built-in audio recorder (no PyAudio needed)
        st.info("🎤 Click the microphone button below and speak your mood clearly")
        audio_bytes = st.audio_input("Record your mood", label_visibility="collapsed")
        
        if audio_bytes is None:
            return ""
        
        # Read audio data if it's a file-like object
        if hasattr(audio_bytes, 'read'):
            audio_data = audio_bytes.read()
        else:
            audio_data = audio_bytes
        
        if not audio_data:
            return ""
        
        # Save audio to temporary file and load it properly
        try:
            # Create temporary file
            with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp_file:
                tmp_file.write(audio_data)
                tmp_path = tmp_file.name
            
            # Load audio from file
            try:
                with sr.AudioFile(tmp_path) as source:
                    audio = r.record(source)
                
                # Recognize speech
                text = r.recognize_google(audio)
                
                # Clean up
                os.unlink(tmp_path)
                
                if text:
                    st.success(f"✓ Heard: '{text}'")
                    return text
                else:
                    return "Could not recognize speech"
                    
            except sr.UnknownValueError:
                os.unlink(tmp_path)
                return "Sorry, I couldn't understand your speech. Please speak clearly."
            except sr.RequestError as e:
                os.unlink(tmp_path)
                return f"Speech service error. Please check internet: {str(e)}"
            except Exception as e:
                if os.path.exists(tmp_path):
                    os.unlink(tmp_path)
                return f"Error processing audio: {str(e)}"
        
        except Exception as e:
            return f"Audio error: {str(e)}. Please try recording again."
    
    except Exception as e:
        return f"Error: {str(e)}"