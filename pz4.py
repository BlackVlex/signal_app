import tkinter as tk
from tkinter import messagebox
from matplotlib.figure import Figure
from thinkdsp import SquareSignal, TriangleSignal
from utils import embed_plot, play_wave

def setup_ui(parent, on_back):
    tk.Label(parent, text="ПЗ4: Алиасинг и DC-компонента", font=("Arial", 14, "bold"), bg="#ecf0f1").pack(pady=10)
    tk.Button(parent, text="← Назад", command=on_back, bg="#e74c3c", fg="white").pack(anchor="w", padx=10)

    plot_frame = tk.Frame(parent, bg="white")
    plot_frame.pack(fill="both", expand=True, padx=10, pady=10)
    fig = Figure(figsize=(10, 5))
    embed_plot(fig, plot_frame)
    ax = fig.subplots(1, 2)

    def task1_aliasing():
        # 1. Прямоугольный сигнал 1100 Гц, частота дискретизации 10000
        sq = SquareSignal(freq=1100)
        wave = sq.make_wave(duration=0.02, framerate=10000)
        spec = wave.make_spectrum()

        ax[0].clear()
        ax[0].plot(wave.ts, wave.ys)
        ax[0].set_title("Прямоугольный сигнал (1100 Гц, fs=10000)")
        ax[0].grid(True)

        ax[1].clear()
        spec.plot(high=5000, ax=ax[1])
        ax[1].set_title("Спектр (наблюдается алиасинг)")
        ax[1].grid(True)
        fig.canvas.draw()

        play_wave(wave)

    def task2_dc():
        # 2. Эксперимент с DC-компонентой
        tri = TriangleSignal(freq=440)
        wave = tri.make_wave(duration=0.01, framerate=11025)
        spec = wave.make_spectrum()

        # Вывод информации в консоль
        print(f"Первые частоты spectrum.fs: {spec.fs[:5]}")
        print(f"Амплитуда на 0 Гц (DC): {spec.amps[0]:.4f}")
        print(f"Фаза на 0 Гц: {spec.angles[0]:.4f}")

        # Модификация DC
        spec_mod = spec.copy()
        spec_mod.hs[0] = 100
        wave_mod = spec_mod.make_wave()

        ax[0].clear()
        ax[0].plot(wave.ts, wave.ys)
        ax[0].set_title("Оригинал (Triangle 440 Гц)")
        ax[0].grid(True)

        ax[1].clear()
        ax[1].plot(wave_mod.ts, wave_mod.ys)
        ax[1].set_title("С добавленной DC (hs[0]=100)")
        ax[1].grid(True)
        fig.canvas.draw()

        messagebox.showinfo("DC Компонента", "Сигнал смещён по вертикали. На правом графике видна постоянная составляющая.")

    btn_frame = tk.Frame(parent, bg="#ecf0f1")
    btn_frame.pack(pady=10)
    tk.Button(btn_frame, text="1. Алиасинг (Square)", command=task1_aliasing, font=("Arial", 12)).pack(side="left", padx=10)
    tk.Button(btn_frame, text="2. DC компонента (Triangle)", command=task2_dc, font=("Arial", 12)).pack(side="left", padx=10)