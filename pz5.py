import tkinter as tk
import numpy as np
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from thinkdsp import Signal, TriangleSignal, SquareSignal
from utils import play_wave, stop_audio

class SawtoothSignal(Signal):
    def __init__(self, freq=440, amp=1.0, offset=0):
        self.freq = freq
        self.amp = amp
        self.offset = offset
    @property
    def period(self): return 1.0 / self.freq
    def evaluate(self, ts):
        ts = np.asarray(ts)
        cycles = self.freq * ts + self.offset / (2 * np.pi)
        frac, _ = np.modf(cycles)
        return self.amp * (2 * frac - 1)

def setup_ui(parent, on_back):
    tk.Label(parent, text="ПЗ5: Пилообразный сигнал и сравнение спектров", font=("Arial", 14, "bold"), bg="#ecf0f1").pack(pady=10)
    tk.Button(parent, text="<- Назад", command=on_back, bg="#e74c3c", fg="white").pack(anchor="w", padx=10)

    btn_container = tk.Frame(parent, bg="#ecf0f1")
    btn_container.pack(fill="x", padx=10, pady=10)
    plot_container = tk.Frame(parent, bg="#ecf0f1")
    plot_container.pack(fill="both", expand=True)

    current_wave = [None]

    def compare():
        freq = 440
        duration = 0.5
        framerate = 10000
        saw_wave = SawtoothSignal(freq).make_wave(duration=duration, framerate=framerate)
        tri_wave = TriangleSignal(freq).make_wave(duration=duration, framerate=framerate)
        squ_wave = SquareSignal(freq).make_wave(duration=duration, framerate=framerate)
        current_wave[0] = saw_wave

        saw_spec = saw_wave.make_spectrum()
        tri_spec = tri_wave.make_spectrum()
        squ_spec = squ_wave.make_spectrum()

        for w in plot_container.winfo_children(): w.destroy()
        fig = Figure(figsize=(10, 6))
        ax = fig.add_subplot(111)
        ax.plot(saw_spec.fs[:80], saw_spec.amps[:80], label='Пилообразный (1/n)', marker='.', alpha=0.8)
        ax.plot(tri_spec.fs[:80], tri_spec.amps[:80], label='Треугольный (1/n^2)', marker='x', alpha=0.8)
        ax.plot(squ_spec.fs[:80], squ_spec.amps[:80], label='Прямоугольный (1/n нечётные)', marker='s', alpha=0.8)
        ax.set_title("Сравнение спектров (первые 80 гармоник)")
        ax.set_xlabel("Частота (Гц)")
        ax.set_ylabel("Амплитуда")
        ax.legend()
        ax.grid(True)
        tk.Label(plot_container, text="ПЗ5: Сравнение спектров", bg="white", font=("Arial", 12, "bold")).pack(pady=5)
        canvas = FigureCanvasTkAgg(fig, master=plot_container)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def play_current():
        if current_wave[0]: play_wave(current_wave[0])

    tk.Button(btn_container, text="Сравнить спектры", command=compare, width=15).pack(side="left", padx=5)
    tk.Button(btn_container, text="Слушать", command=play_current, width=15, bg="#2ecc71", fg="white").pack(side="left", padx=5)
    tk.Button(btn_container, text="Стоп", command=stop_audio, width=15, bg="#e74c3c", fg="white").pack(side="left", padx=5)