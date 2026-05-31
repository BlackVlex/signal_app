import os
import numpy as np
import pygame
from tkinter import filedialog, messagebox
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# Инициализация аудио
pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)

def play_wave(wave_obj):
    """Воспроизводит wave из thinkdsp"""
    # Конвертируем данные в 16-битный формат для pygame
    audio_data = (wave_obj.ys * 32767).astype(np.int16)
    sound = pygame.sndarray.make_sound(audio_data)
    sound.play()

def load_wav_files():
    """Открывает диалог выбора WAV файлов"""
    files = filedialog.askopenfilenames(filetypes=[("WAV files", "*.wav")])
    return list(files)

def embed_plot(fig, parent_frame):
    """Встраивает matplotlib фигуру в tkinter"""
    canvas = FigureCanvasTkAgg(fig, master=parent_frame)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True)
    return canvas