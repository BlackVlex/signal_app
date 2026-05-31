import tkinter as tk
from tkinter import messagebox
from matplotlib.figure import Figure
from thinkdsp import CosSignal, SinSignal
from utils import embed_plot, play_wave

def stretch(wave, factor):
    new_wave = wave.copy()
    new_wave.ts /= factor
    new_wave.framerate *= factor
    return new_wave

def setup_ui(parent, on_back):
    tk.Label(parent, text="ПЗ3: Сложный сигнал и изменение скорости (stretch)", font=("Arial", 14, "bold"), bg="#ecf0f1").pack(pady=10)
    tk.Button(parent, text="← Назад", command=on_back, bg="#e74c3c", fg="white").pack(anchor="w", padx=10)

    plot_frame = tk.Frame(parent, bg="white")
    plot_frame.pack(fill="both", expand=True, padx=10, pady=10)
    fig = Figure(figsize=(10, 4))
    embed_plot(fig, plot_frame)
    ax = fig.add_subplot(111)

    wave_orig = None

    def generate():
        nonlocal wave_orig
        # Сигнал из кратных (440, 880) и некратной (1000) частот
        sig = CosSignal(440) + SinSignal(880) + CosSignal(1000)
        wave_orig = sig.make_wave(duration=2.0, framerate=44100)
        
        spec = wave_orig.make_spectrum()
        ax.clear()
        spec.plot(high=2000, ax=ax)
        ax.set_title("Спектр сложного сигнала")
        ax.set_xlabel("Частота (Гц)")
        ax.set_ylabel("Амплитуда")
        ax.grid(True)
        fig.canvas.draw()
        play_wave(wave_orig)

    def play_stretch(factor):
        if not wave_orig:
            messagebox.showwarning("Внимание", "Сначала сгенерируйте сигнал!")
            return
        w_stretched = stretch(wave_orig, factor)
        play_wave(w_stretched)
        messagebox.showinfo("Stretch", f"Воспроизведено с коэффициентом {factor}")

    tk.Button(parent, text="Генерировать сигнал и спектр", command=generate, font=("Arial", 12)).pack(pady=5)
    
    sf = tk.Frame(parent, bg="#ecf0f1")
    sf.pack(pady=5)
    tk.Label(sf, text="Изменение скорости:", bg="#ecf0f1").pack(side="left", padx=10)
    tk.Button(sf, text="Замедлить (0.5x)", command=lambda: play_stretch(0.5)).pack(side="left", padx=5)
    tk.Button(sf, text="Ускорить (2.0x)", command=lambda: play_stretch(2.0)).pack(side="left", padx=5)