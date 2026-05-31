import os
import numpy as np
import winsound
import tempfile
from tkinter import filedialog, messagebox
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

def play_wave(wave_obj):
    """Воспроизводит wave через winsound (только для Windows)"""
    # Конвертируем в 8-битный unsigned PCM для winsound
    audio_data = ((wave_obj.ys + 1) * 127.5).astype(np.uint8)
    
    # Создаем временный WAV файл
    with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as tmp:
        tmp_name = tmp.name
    
    try:
        # Простой WAV заголовок для 8-bit mono
        import wave
        with wave.open(tmp_name, 'wb') as wf:
            wf.setnchannels(1)
            wf.setsampwidth(1)  # 1 байт = 8 бит
            wf.setframerate(int(wave_obj.framerate))
            wf.writeframes(audio_data.tobytes())
        
        # Воспроизводим
        winsound.PlaySound(tmp_name, winsound.SND_FILENAME | winsound.SND_ASYNC)
    finally:
        # Удаляем временный файл с небольшой задержкой
        import time
        time.sleep(0.1)
        try: os.unlink(tmp_name)
        except: pass

def load_wav_files():
    files = filedialog.askopenfilenames(filetypes=[("WAV files", "*.wav")])
    return list(files)

def embed_plot(fig, parent_frame):
    canvas = FigureCanvasTkAgg(fig, master=parent_frame)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True)
    return canvas