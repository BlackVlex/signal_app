import tkinter as tk
from tkinter import messagebox
from matplotlib.figure import Figure
from thinkdsp import PinkNoise, UncorrelatedGaussianNoise, read_wave
import numpy as np
from utils import embed_plot, play_wave, load_wav_files

def setup_ui(parent, on_back):
    tk.Label(parent, text="ПЗ9: Розовый шум, ураган, ТВ помехи", font=("Arial", 14, "bold"), bg="#ecf0f1").pack(pady=10)
    tk.Button(parent, text="← Назад", command=on_back, bg="#e74c3c", fg="white").pack(anchor="w", padx=10)

    plot_frame = tk.Frame(parent, bg="white")
    plot_frame.pack(fill="both", expand=True, padx=10, pady=10)
    fig = Figure(figsize=(10, 5))
    embed_plot(fig, plot_frame)
    ax = fig.add_subplot(111)

    # Инициализация: Розовый шум + Белый шум для сравнения (по заданию)
    signals = {
        "Розовый шум": PinkNoise(1.0).make_wave(2.0, 22050),
        "Белый шум (сравнение)": UncorrelatedGaussianNoise(1.0).make_wave(2.0, 22050)
    }
    status_var = tk.StringVar(value="Розовый и Белый шум готовы. Загрузите файлы (ураган/ТВ).")
    tk.Label(parent, textvariable=status_var, bg="#ecf0f1").pack()

    def load_nature():
        paths = load_wav_files()
        if not paths:
            return
        for i, p in enumerate(paths):
            try:
                w = read_wave(p)
                w.normalize()
                # Приводим к единой длине/частоте
                target_len = int(22050 * 2.0)
                if len(w.ys) < target_len:
                    w.ys = np.pad(w.ys, (0, target_len - len(w.ys)))
                    w.ts = np.arange(target_len) / 22050
                else:
                    w.ys = w.ys[:target_len]
                    w.ts = w.ts[:target_len]
                signals[f"Файл {i+1}"] = w
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось загрузить {p}:\n{e}")
        status_var.set(f"Загружено файлов: {len(paths)}. Всего сигналов: {len(signals)}")

    def plot_spectra():
        ax.clear()
        for name, w in signals.items():
            spec = w.make_spectrum()
            # Используем semilogy, чтобы хорошо видеть спад 1/f у розового шума
            ax.semilogy(spec.fs[1:], spec.amps[1:], label=name, linewidth=1.5)
        ax.set_title("Сравнение спектров (Розовый vs Белый vs Природа)")
        ax.set_xlabel("Частота (Гц)")
        ax.set_ylabel("Амплитуда (лог.)")
        ax.legend()
        ax.grid(True, which="both", alpha=0.3)
        ax.set_xlim(0, 1000) # Основная разница видна на низких частотах
        fig.canvas.draw()

    def plot_integral():
        ax.clear()
        for name, w in signals.items():
            spec = w.make_spectrum()
            integ = spec.make_integrated_spectrum()
            integ.plot_power(ax=ax, label=name)
        ax.set_title("Интегральные спектры")
        ax.set_xlabel("Частота (Гц)")
        ax.set_ylabel("Накопленная мощность")
        ax.legend()
        ax.grid(True)
        ax.set_xlim(0, 1000)
        fig.canvas.draw()

    def plot_spectrogram():
        if not signals: return
        name = list(signals.keys())[0]
        w = signals[name]
        ax.clear()
        sg = w.make_spectrogram(seg_length=512)
        sg.plot(high=1000, ax=ax)
        ax.set_title(f"Спектрограмма: {name}")
        ax.set_xlabel("Время (с)")
        ax.set_ylabel("Частота (Гц)")
        fig.canvas.draw()

    def play_current():
        if not signals: return
        name = list(signals.keys())[0]
        play_wave(signals[name])

    btn_frame = tk.Frame(parent, bg="#ecf0f1")
    btn_frame.pack(pady=10)
    tk.Button(btn_frame, text="Загрузить WAV", command=load_nature).pack(side="left", padx=5)
    tk.Button(btn_frame, text="Спектры", command=plot_spectra).pack(side="left", padx=5)
    tk.Button(btn_frame, text="Интегральный", command=plot_integral).pack(side="left", padx=5)
    tk.Button(btn_frame, text="Спектрограмма", command=plot_spectrogram).pack(side="left", padx=5)
    tk.Button(btn_frame, text="Слушать", command=play_current).pack(side="left", padx=5)