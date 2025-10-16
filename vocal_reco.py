import speech_recognition as sr
from pydub import AudioSegment
import os

def recognize_speech_from_mp3(mp3_file_path):
    """
    Recognize speech from an MP3 file and return the transcribed text.

    Args:
        mp3_file_path (str): Path to the MP3 file.

    Returns:
        str: The recognized text, or None if recognition fails.
    """
    # Convertion du fichier mp3 en .wav pour compatibilité
    try:
        sound = AudioSegment.from_mp3(mp3_file_path)
        sound.export("temp.wav", format="wav")
    except Exception as e:
        print(f"Error during audio conversion: {e}")
        return None

    recognizer = sr.Recognizer()

    # Charger le fichier audio généré
    try:
        with sr.AudioFile("temp.wav") as source:
            audio_data = recognizer.record(source)

            try:
                # Recognize the speech with French language model
                text = recognizer.recognize_google(audio_data, language="fr-FR")
                print("Recognized speech: ", text)
                return text
            except sr.UnknownValueError:
                print("Speech recognition could not understand the audio.")
            except sr.RequestError as e:
                print(f"Could not request results from service; {e}")
    except Exception as e:
        print(f"Error loading audio file: {e}")
    finally:
        # Supprimer le fichier temporaire
        if os.path.exists("temp.wav"):
            os.remove("temp.wav")

    return None