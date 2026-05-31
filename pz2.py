import tkinter as tk
from tkinter import messagebox
import numpy as np
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from thinkdsp import read_wave
from utils import play_wave, stop_audio, load_wav_files

def setup_ui(parent, on_back):
    tk.Label(parent, text="ПЗ2: Обработка WAV файлов", font=("Arial", 14, "bold"), bg="#ecf0f1").pack(pady=10)
    tk.Button(parent, text="<- Назад", command=on_back, bg="#e74c3c", fg="white").pack(anchor="w", padx=10)

    btn_container = tk.Frame(parent, bg="#ecf0f1")
    btn_container.pack(fill="x", padx=10, pady=10)
    plot_container = tk.Frame(parent, bg="#ecf0f1")
    plot_container.pack(fill="both", expand=True)

    loaded_waves = []
    current_wave = [None]
    status_var = tk.StringVar(value="Файлы не выбраны")
    tk.Label(parent, textvariable=status_var, bg="#ecf0f1").pack()

    def load_files():
        paths = load_wav_files()
        if len(paths) < 2:
            messagebox.showwarning("Внимание", "Выберите минимум 2 файла!")
            return
        loaded_waves.clear()
        try:
            w1 = read_wave(paths[0])
            w2 = read_wave(paths[1])
            if w1.framerate != w2.framerate:
                messagebox.showerror("Ошибка", "Частоты дискретизации не совпадают!")
                return
            loaded_waves.extend([w1, w2])
            status_var.set(f"Загружены: {len(paths)} файлов")
        except Exception as e:
            messagebox.showerror("Ошибка", str(e))

    def process():
        if len(loaded_waves) < 2:
            messagebox.showwarning("Внимание", "Сначала загрузите файлы!")
            return
        w1, w2 = loaded_waves
        min_len = min(len(w1.ys), len(w2.ys))
        ys_sum = w1.ys[:min_len] + w2.ys[:min_len]
        wave_sum = w1.copy()
        wave_sum.ys = ys_sum
        wave_sum.ts = w1.ts[:min_len]
        wave_sum.normalize()
        wave_sum.apodize()
        current_wave[0] = wave_sum

        for w in plot_container.winfo_children(): w.destroy()
        fig = Figure(figsize=(10, 4))
        ax = fig.add_subplot(111)
        ax.plot(wave_sum.ts, wave_sum.ys, linewidth=0.5)
        ax.set_title("Сумма WAV + normalize/apodize")
        ax.set_xlabel("Время (с)")
        ax.set_ylabel("Амплитуда")
        ax.grid(True)
        tk.Label(plot_container, text="ПЗ2: Результат", bg="white", font=("Arial", 12, "bold")).pack(pady=5)
        canvas = FigureCanvasTkAgg(fig, master=plot_container)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def play_current():
        if current_wave[0]: play_wave(current_wave[0])

    tk.Button(btn_container, text="Загрузить WAV", command=load_files, width=15).pack(side="left", padx=5)
    tk.Button(btn_container, text="Сложить и построить", command=process, width=15).pack(side="left", padx=5)
    tk.Button(btn_container, text="Слушать", command=play_current, width=15, bg="#2ecc71", fg="white").pack(side="left", padx=5)
    tk.Button(btn_container, text="Стоп", command=stop_audio, width=15, bg="#e74c3c", fg="white").pack(side="left", padx=5)