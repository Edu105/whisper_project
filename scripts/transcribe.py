import os
import whisper
import logging
from datetime import datetime

# --- Configuración de Carpetas ---
# 'audio_videos/': Coloca aquí tus archivos de audio o video
# 'transcripciones/': Aquí se guardarán las transcripciones (.txt)
# 'logs/': Aquí se guardarán los registros de errores y éxitos
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT_DIR = os.path.join(BASE_DIR, "audio_videos")
OUTPUT_DIR = os.path.join(BASE_DIR, "transcripciones")
LOG_DIR = os.path.join(BASE_DIR, "logs")

# Modelo de Whisper: tiny, base, small, medium, large
# 'base' es un buen equilibrio entre velocidad y precisión.
MODEL_NAME = "base"

# Configuración de Logs
os.makedirs(LOG_DIR, exist_ok=True)
logging.basicConfig(
    filename=os.path.join(LOG_DIR, "transcription.log"),
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def transcribe_all():
    """
    Escanea la carpeta 'audio_videos', transcribe archivos nuevos y guarda el resultado en 'transcripciones'.
    """
    if not os.path.exists(INPUT_DIR):
        os.makedirs(INPUT_DIR)
        print(f"Carpeta '{INPUT_DIR}' creada. Por favor, coloca tus audios allí.")
        return

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    # Extensiones permitidas (puedes añadir más si es necesario)
    EXTENSIONS = ('.mp3', '.m4a', '.wav', '.flac', '.mp4', '.mkv', '.avi', '.mov')
    
    files = [f for f in os.listdir(INPUT_DIR) if f.lower().endswith(EXTENSIONS)]
    
    if not files:
        print(f"No se encontraron archivos en '{INPUT_DIR}'.")
        return

    print(f"Cargando modelo '{MODEL_NAME}' de Whisper...")
    try:
        model = whisper.load_model(MODEL_NAME)
    except Exception as e:
        print(f"Error al cargar el modelo: {e}")
        logging.error(f"Error al cargar el modelo: {e}")
        return

    print(f"Se encontraron {len(files)} archivos para procesar.\n")

    for filename in files:
        input_path = os.path.join(INPUT_DIR, filename)
        output_filename = os.path.splitext(filename)[0] + ".txt"
        output_path = os.path.join(OUTPUT_DIR, output_filename)
        
        # Evitar procesar archivos que ya tienen transcripción
        if os.path.exists(output_path):
            print(f"[-] Saltando: {filename} (ya existe la transcripción).")
            continue
            
        print(f"[+] Transcribiendo: {filename}...")
        start_time = datetime.now()
        
        try:
            # Realizar la transcripción
            # fp16=False para evitar advertencias de CPU
            result = model.transcribe(input_path, fp16=False)
            
            # Guardar el resultado en un archivo .txt
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(result["text"].strip())
            
            duration = datetime.now() - start_time
            logging.info(f"Éxito: {filename} transcribido en {duration}")
            print(f"    ✓ Completado: {output_filename}")
            
        except Exception as e:
            logging.error(f"Error procesando {filename}: {str(e)}")
            print(f"    ✗ Error en {filename}. Revisa logs/transcription.log")

if __name__ == "__main__":
    transcribe_all()
