import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator

duration = 5
sample_rate = 44100

print("Bicaralah sekarang...")
recording = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype="int16")
sd.wait()
wav.write("output.wav", sample_rate, recording)
print("perekaman selesai, sekarang memproses")

recognizer = sr.Recognizer()
with sr.AudioFile("output.wav") as source:
    audio = recognizer.record(source)

try:
    text = recognizer.recognize_google(audio, language="id-ID")
    print("Kamu berkata:", text)

    lang = input("Kamu mau bahasa apa? en: English, ru: Rusia ")
    translator = Translator()
    translated = translator.translate(text, dest=lang)  # Kode 'es' adalah kode untuk bahasa Spanyol
    print("🌍 Terjemahan ke {lang}:", translated.text)
except sr.UnknownValueError:
    print("Suara tidak dapat dikenali.")
except sr.RequestError as e:
    print(f"Error layanan: {e}")

