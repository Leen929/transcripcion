import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random
import time
 
# === Configuración ===
sample_rate = 44100
duration = 4  # segundos de grabación
max_errors = 3
score = 0
errors = 0
 
# === Palabras por nivel ===
words_by_level = {
    "facil": ["gato", "perro", "manzana", "leche", "sol","pato","libro","lapiz","agua"],
    "medio": ["plátano", "escuela", "amigo", "ventana", "amarillo","museo","noche","dibujar","aretes","luna"],
    "dificil": ["tecnología", "universidad", "información", "pronunciación", "imaginación","luciernagas","fracciones"]
    }
 
# === Selección de dificultad ===
print("🎮 ¡Bienvenido al juego 'Speak Right'!")
print("Elige tu nivel de dificultad: facil / medio / dificil")
level = input(">>> ").strip().lower()
while level not in words_by_level:
    print("❗ Nivel no encontrado. Intenta de nuevo.")
    level = input(">>> ").strip().lower()
 
word_list = words_by_level[level]
random.shuffle(word_list)
print(f"\n🟢 Nivel de dificultad: {level.capitalize()}")
print("🧠 Verás una palabra en español. Intenta pronunciar su traducción al inglés.")
time.sleep(2)
 
# === Inicialización de herramientas ===
recognizer = sr.Recognizer()
translator = Translator()
 
# === Bucle principal del juego ===
for word in word_list:
    print(f"\n📣 Palabra: {word}")
    # 🎙 Grabando voz
    print("🎙 Habla ahora...")
    recording = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype="int16")
    sd.wait()
    wav.write("output.wav", sample_rate, recording)
    print("✅ Grabación completa, reconociendo...")
 
    try:
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)
            recognised = recognizer.recognize_google(audio, language="en").lower()
            print("📝 Dijiste:", recognised)
            translation = translator.translate(word, src="es", dest="en").text.lower()
            print("🔤 Traducción:", translation)
 
            # Comparar respuesta
            if recognised == translation:
                score += 1
                print("✅ ¡Correcto! +1 punto")
            else:
                errors += 1
                print(f"❌ No del todo. Se esperaba: {translation}. Errores: {errors}/{max_errors}")
            if errors >= max_errors:
                print("\n💀 Juego terminado. Cometiste 3 errores.")
                break
    except sr.UnknownValueError:
        errors += 1
        print(f"😕 No se pudo reconocer el habla. Errores: {errors}/{max_errors}")
        if errors >= max_errors:
            print("\n💀 Juego terminado. Cometiste 3 errores.")
            break
    except sr.RequestError as e:
        print(f"❗ Error del servicio: {e}")
        break
 
# === Resultados ===
print(f"\n🏁 ¡Felicidades! Tu puntuación es: {score}")