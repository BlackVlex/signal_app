import tkinter as tk
import numpy as np
from matplotlib.figure import Figure
from thinkdsp import Signal, TriangleSignal, SquareSignal
from utils import embed_plot

class SawtoothSignal(Signal):
    """Пилообразный сигнал (линейно растет от -1 до 1)"""
    def __init__(self, freq=440, amp=1.0, offset=0):
        self.freq = freq
        self.amp = amp
        self.offset = offset

    @property
    def period(self):
        return 1.0 / self.freq

    def evaluate(self, ts):
        ts = np.asarray(ts)
        cycles = self.freq * ts + self.offset / (2 * np.pi)
        frac, _ = np.modf(cycles)
        # Преобразуем [0, 1) в [-1, 1)
        return self.amp * (2 * frac - 1)

def setup_ui(parent, on_back):
    tk.Label(parent, text="ПЗ5: Пилообразный сигнал и сравнение спектров", font=("Arial", 14, "bold"), bg="#ecf0f1").pack(pady=10)
    tk.Button(parent, text="← Назад", command=on_back, bg="#e74c3c", fg="white").pack(anchor="w", padx=10)

    plot_frame = tk.Frame(parent, bg="white")
    plot_frame.pack(fill="both", expand=True, padx=10, pady=10)
    fig = Figure(figsize=(10, 6))
    canvas = embed_plot(fig, plot_frame)
    ax = fig.add_subplot(111)

    def run_comparison():
        freq = 440
        duration = 0.5
        framerate = 10000

        # Создаем сигналы
        saw_wave = SawtoothSignal(freq).make_wave(duration=duration, framerate=framerate)
        tri_wave = TriangleSignal(freq).make_wave(duration=duration, framerate=framerate)
        squ_wave = SquareSignal(freq).make_wave(duration=duration, framerate=framerate)

        # Вычисляем спектры
        saw_spec = saw_wave.make_spectrum()
        tri_spec = tri_wave.make_spectrum()
        squ_spec = squ_wave.make_spectrum()

        ax.clear()
        # Строим первые 80 гармоник
        ax.plot(saw_spec.fs[:80], saw_spec.amps[:80], label='Пилообразный (1/n)', marker='.', linestyle='-', alpha=0.8)
        ax.plot(tri_spec.fs[:80], tri_spec.amps[:80], label='Треугольный (1/n²)', marker='x', linestyle='-', alpha=0.8)
        ax.plot(squ_spec.fs[:80], squ_spec.amps[:80], label='Прямоугольный (1/n нечётные)', marker='s', linestyle='-', alpha=0.8)

        ax.set_title("Сравнение спектров (первые 80 гармоник)")
        ax.set_xlabel("Частота (Гц)")
        ax.set_ylabel("Амплитуда")
        ax.legend()
        ax.grid(True)
        fig.canvas.draw()

    tk.Button(parent, text="Сравнить спектры", command=run_comparison, font=("Arial", 12)).pack(pady=15)