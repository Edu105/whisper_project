# Whisper Automation Project 🎙️📝

Este proyecto automatiza la transcripción de archivos de audio y video utilizando la librería **OpenAI Whisper**.

## Estructura del Proyecto

- `audio_videos/`: Carpeta para colocar los archivos a transcribir (mp3, mp4, wav, etc.).
- `transcripciones/`: Carpeta donde se guardarán los resultados en formato `.txt`.
- `scripts/`: Contiene el script principal de automatización.
- `logs/`: Registros de ejecución y errores.
- `venv/`: Entorno virtual de Python (no se sube al repositorio).

## Requisitos

- Python 3.8+
- FFmpeg (instalado en el sistema)
- Librerías de Python: `openai-whisper`, `torch`, `setuptools-rust`

## Instalación y Uso

1. Clonar el repositorio.
2. Crear y activar el entorno virtual:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install openai-whisper setuptools-rust
   ```
3. Colocar los archivos en `audio_videos/`.
4. Ejecutar el script:
   ```bash
   python scripts/transcribe.py
   ```

## Características
- Soporte multilingüe (detecta el idioma automáticamente).
- Evita procesar archivos que ya han sido transcribidos.
- Genera logs detallados en la carpeta `logs/`.
