import tkinter as tk
from matplotlib.figure import Figure
from thinkdsp import Chirp
import numpy as np
from utils import embed_plot, play_wave

class SawtoothChirp(Chirp):
    """Пилообразный чирп: частота меняется линейно, форма волны - пилообразная"""
    def evaluate(self, ts):
        ts = np.asarray(ts)
        t0, t1 = ts[0], ts[-1]
        # Линейное изменение частоты от start до end
        freqs = self.start + (self.end - self.start) * (ts - t0) / (t1 - t0)
        dts = np.diff(ts, prepend=0)
        dphis = 2 * np.pi * freqs * dts
        phases = np.cumsum(dphis)
        cycles = phases / (2 * np.pi)
        frac, _ = np.modf(cycles)
        # Преобразование в пилообразную форму [-1, 1]
        from thinkdsp import unbias, normalize
        ys = normalize(unbias(frac), self.amp)
        return ys

def setup_ui(parent, on_back):
    tk.Label(parent, text="ПЗ6: Chirp и SawtoothChirp", font=("Arial", 14, "bold"), bg="#ecf0f1").pack(pady=10)
    tk.Button(parent, text="← Назад", command=on_back, bg="#e74c3c", fg="white").pack(anchor="w", padx=10)

    plot_frame = tk.Frame(parent, bg="white")
    plot_frame.pack(fill="both", expand=True, padx=10, pady=10)
    fig = Figure(figsize=(10, 5))
    embed_plot(fig, plot_frame)
    ax = fig.add_subplot(111)

    def task1_chirp():
        # 1. Обычный Chirp
        chirp = Chirp(start=440, end=880, amp=1.0)
        wave = chirp.make_wave(duration=1.0, framerate=11025)
        spec = wave.make_spectrum()
        
        ax.clear()
        spec.plot(high=1000, ax=ax)
        ax.set_title("Спектр обычного Chirp (440-880 Гц)")
        ax.set_xlabel("Частота (Гц)")
        ax.set_ylabel("Амплитуда")
        ax.grid(True)
        fig.canvas.draw()
        play_wave(wave)

    def task2_saw_chirp():
        # 2. SawtoothChirp (2500-3000 Гц)
        saw_chirp = SawtoothChirp(start=2500, end=3000, amp=1.0)
        wave = saw_chirp.make_wave(duration=1.0, framerate=20000)
        
        # Спектрограмма показывает линейный рост частоты
        sg = wave.make_spectrogram(seg_length=512)
        ax.clear()
        sg.plot(high=3500, ax=ax)
        ax.set_title("Спектрограмма SawtoothChirp (2500-3000 Гц)")
        ax.set_xlabel("Время (с)")
        ax.set_ylabel("Частота (Гц)")
        fig.canvas.draw()
        play_wave(wave)

    btn_frame = tk.Frame(parent, bg="#ecf0f1")
    btn_frame.pack(pady=10)
    tk.Button(btn_frame, text="1. Обычный Chirp (спектр)", command=task1_chirp, font=("Arial", 12)).pack(side="left", padx=10)
    tk.Button(btn_frame, text="2. SawtoothChirp (спектрограмма)", command=task2_saw_chirp, font=("Arial", 12)).pack(side="left", padx=10)