import tkinter as tk
import numpy as np
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from thinkdsp import Chirp
from scipy import signal as scipy_signal
from utils import play_wave, stop_audio

class SawtoothChirp(Chirp):
    def evaluate(self, ts):
        ts = np.asarray(ts)
        t0, t1 = ts[0], ts[-1]
        freqs = self.start + (self.end - self.start) * (ts - t0) / (t1 - t0)
        dts = np.diff(ts, prepend=0)
        dphis = 2 * np.pi * freqs * dts
        phases = np.cumsum(dphis)
        cycles = phases / (2 * np.pi)
        frac, _ = np.modf(cycles)
        from thinkdsp import unbias, normalize
        return normalize(unbias(frac), self.amp)

def setup_ui(parent, on_back):
    tk.Label(parent, text="ПЗ6: Chirp и SawtoothChirp", font=("Arial", 14, "bold"), bg="#ecf0f1").pack(pady=10)
    tk.Button(parent, text="<- Назад", command=on_back, bg="#e74c3c", fg="white").pack(anchor="w", padx=10)

    btn_container = tk.Frame(parent, bg="#ecf0f1")
    btn_container.pack(fill="x", padx=10, pady=10)
    plot_container = tk.Frame(parent, bg="#ecf0f1")
    plot_container.pack(fill="both", expand=True)

    current_wave = [None]

    def plot_chirp():
        chirp = Chirp(start=440, end=880, amp=1.0)
        wave = chirp.make_wave(duration=1.0, framerate=11025)
        current_wave[0] = wave
        spec = wave.make_spectrum()

        for w in plot_container.winfo_children(): w.destroy()
        fig = Figure(figsize=(10, 4))
        ax = fig.add_subplot(111)
        
        # ИСПРАВЛЕНО: прямой вызов ax.plot
        idx = min(range(len(spec.fs)), key=lambda k: abs(spec.fs[k] - 1000))
        ax.plot(spec.fs[:idx], spec.amps[:idx])
        
        ax.set_title("Спектр обычного Chirp (440-880 Гц)")
        ax.set_xlabel("Частота (Гц)")
        ax.set_ylabel("Амплитуда")
        ax.grid(True)
        tk.Label(plot_container, text="ПЗ6: Chirp спектр", bg="white", font=("Arial", 12, "bold")).pack(pady=5)
        canvas = FigureCanvasTkAgg(fig, master=plot_container)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def plot_saw_chirp():
        saw_chirp = SawtoothChirp(start=2500, end=3000, amp=1.0)
        wave = saw_chirp.make_wave(duration=1.0, framerate=20000)
        current_wave[0] = wave

        for w in plot_container.winfo_children(): w.destroy()
        fig = Figure(figsize=(10, 5))
        ax = fig.add_subplot(111)
        f_sg, t_sg, Sxx = scipy_signal.spectrogram(wave.ys, wave.framerate, window='hann', nperseg=512, noverlap=256)
        im = ax.pcolormesh(t_sg, f_sg, 10 * np.log10(Sxx + 1e-10), shading='gouraud', cmap='viridis')
        ax.set_title("Спектрограмма SawtoothChirp (2500-3000 Гц)")
        ax.set_xlabel("Время (с)")
        ax.set_ylabel("Частота (Гц)")
        ax.set_ylim(0, 3500)
        fig.colorbar(im, ax=ax, label='Мощность (dB)')
        fig.tight_layout()
        tk.Label(plot_container, text="ПЗ6: SawtoothChirp спектрограмма", bg="white", font=("Arial", 12, "bold")).pack(pady=5)
        canvas = FigureCanvasTkAgg(fig, master=plot_container)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def play_current():
        if current_wave[0]: play_wave(current_wave[0])

    tk.Button(btn_container, text="1. Chirp спектр", command=plot_chirp, width=15).pack(side="left", padx=5)
    tk.Button(btn_container, text="2. SawtoothChirp спектрограмма", command=plot_saw_chirp, width=15).pack(side="left", padx=5)
    tk.Button(btn_container, text="Слушать", command=play_current, width=15, bg="#2ecc71", fg="white").pack(side="left", padx=5)
    tk.Button(btn_container, text="Стоп", command=stop_audio, width=15, bg="#e74c3c", fg="white").pack(side="left", padx=5)