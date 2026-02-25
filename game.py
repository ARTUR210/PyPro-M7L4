import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random
import time

sample_rate = 44100
duration = 4
max_errors = 3
score = 9
errors = 0

words_by_level = {
  "mudah": ["kucing", "anjing", "apel", "susu", "matahari"],
  "sedang": ["pisang", "sekolah", "teman", "jendela", "kuning"],
  "sulit": ["teknologi", "universitas", "informasi", "pengucapan", "imajinasi"]
}

print( "🎮 selamat datang di game speak right 👋")

print("pilih tingkat kesulitan: mudah/sedang/sulit")
level = input(">>> ").strip().lower()

while level not in words_by_level:
    print("anda salah memilih. coba lagi")
    level = input(">>> ").strip().lower()

word_list = words_by_level[level]
random.shuffle(word_list)

print(f"\n🟢 Tingkat kesulitan: {level.capitalize()}")
print("🧠 Kamu akan melihat sebuah kata dalam Bahasa indonesia. Coba ucapkan terjemahan Bahasa Spanyolnya.")
time.sleep(2)

# === Inisialisasi alat ===
recognizer = sr.Recognizer()
translator = Translator()

# === Loop utama game ===
for word in word_list:
    print(f"\n📣 Kata: {word}")

    # 🎙️ Merekam suara
    print("🎙️ Bicara sekarang...")
    recording = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype="int16")
    sd.wait()
    wav.write("output.wav", sample_rate, recording)
    print("✅ Rekaman selesai, sedang mengenali...")

    try:
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)

        recognised = recognizer.recognize_google(audio, language="es").lower()
        print("📝 Kamu bilang:", recognised)

        try:
            translation = translator.translate(word, src="id", dest="es").text.lower()
        except Exception:
            print("⚠️ <Ada masalah dengan layanan terjemahan. Melewatkan kata tanpa mengurangi poin.")
            continue
        print("🔤 Terjemahan:", translation)

    # Membandingkan jawaban
        if recognised == translation:
            score += 1
            print("✅ Benar! +1 poin")
        else:
            errors += 1
            print(f"❌ Kurang tepat. Yang diharapkan: {translation}. Kesalahan: {errors}/{max_errors}")

        if errors >= max_errors:
            print("\n💀 Game over. Kamu membuat 3 kesalahan.")
            break

    except sr.UnknownValueError:
        errors += 1
        print(f"😕 Suara tidak bisa dikenali. Kesalahan: {errors}/{max_errors}")
        if errors >= max_errors:
            print("\n💀 Game over. Kamu membuat 3 kesalahan.")
            break

    except sr.RequestError as e:
        print(f"❗ Ada masalah dengan layanan: {e}")
        break

# === Hasil ===
print(f"\n🏁 Selamat! Skormu adalah: {score}")