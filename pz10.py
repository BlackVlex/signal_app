import tkinter as tk
import numpy as np
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from thinkdsp import UncorrelatedGaussianNoise, BrownianNoise, PinkNoise, read_wave
from scipy import signal as scipy_signal
from utils import play_wave, stop_audio, load_wav_files

def setup_ui(parent, on_back):
    tk.Label(parent, text="ПЗ10: Гауссов шум и сравнение типов шумов", font=("Arial", 14, "bold"), bg="#ecf0f1").pack(pady=10)
    tk.Button(parent, text="← Назад", command=on_back, bg="#e74c3c", fg="white").pack(anchor="w", padx=10)

    btn_container = tk.Frame(parent, bg="#ecf0f1")
    btn_container.pack(fill="x", padx=10, pady=10)

    plot_container = tk.Frame(parent, bg="#ecf0f1")
    plot_container.pack(fill="both", expand=True)

    signals = {
        "Гауссов (белый)": UncorrelatedGaussianNoise(1.0).make_wave(2.0, 22050),
        "Броуновский": BrownianNoise(1.0).make_wave(2.0, 22050),
        "Розовый": PinkNoise(1.0).make_wave(2.0, 22050)
    }
    status_var = tk.StringVar(value="Генерированные шумы готовы. Загрузите WAV файлы.")
    tk.Label(parent, textvariable=status_var, bg="#ecf0f1").pack()

    def load_files():
        paths = load_wav_files()
        if not paths: return
        for i, p in enumerate(paths):
            try:
                w = read_wave(p)
                w.normalize()
                target = int(22050 * 2.0)
                if len(w.ys) < target:
                    w.ys = np.pad(w.ys, (0, target - len(w.ys)))
                    w.ts = np.arange(target) / 22050
                else:
                    w.ys = w.ys[:target]
                    w.ts = w.ts[:target]
                signals[f"Файл {i+1}"] = w
            except Exception as e:
                print(f"Load error {p}: {e}")
        status_var.set(f"Загружено: {len(paths)} файлов.")

    def show_spectrum():
        for w in plot_container.winfo_children():
            w.destroy()
        fig = Figure(figsize=(10, 4))
        ax = fig.add_subplot(111)
        for name, w in signals.items():
            spec = w.make_spectrum()
            ax.semilogy(spec.fs[1:], spec.amps[1:], label=name, linewidth=1.5)
        ax.set_title("Сравнение спектров шумов")
        ax.set_xlabel("Частота (Гц)")
        ax.set_ylabel("Амплитуда (лог.)")
        ax.legend()
        ax.grid(True, alpha=0.3, which="both")
        ax.set_xlim(0, 5000)
        tk.Label(plot_container, text="Спектр", bg="white", font=("Arial", 12, "bold")).pack(pady=5)
        canvas = FigureCanvasTkAgg(fig, master=plot_container)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def show_integral():
        for w in plot_container.winfo_children():
            w.destroy()
        fig = Figure(figsize=(10, 4))
        ax = fig.add_subplot(111)
        for name, w in signals.items():
            spec = w.make_spectrum()
            integ = spec.make_integrated_spectrum()
            ax.plot(integ.fs, integ.cs, label=name, linewidth=1.5)
        ax.set_title("Интегральные спектры")
        ax.set_xlabel("Частота (Гц)")
        ax.set_ylabel("Накопленная мощность")
        ax.legend()
        ax.grid(True, alpha=0.3)
        ax.set_xlim(0, 5000)
        tk.Label(plot_container, text="Интегральный спектр", bg="white", font=("Arial", 12, "bold")).pack(pady=5)
        canvas = FigureCanvasTkAgg(fig, master=plot_container)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def show_spectrogram():
        for w in plot_container.winfo_children():
            w.destroy()
        n = len(signals)
        if n == 0: return
        fig = Figure(figsize=(10, 3.5 * n))
        axes = fig.subplots(n, 1)
        if n == 1: axes = [axes]
        for i, (name, w) in enumerate(signals.items()):
            ax = axes[i]
            f_sg, t_sg, Sxx = scipy_signal.spectrogram(
                w.ys, w.framerate, window='hann', nperseg=512, noverlap=256
            )
            im = ax.pcolormesh(t_sg, f_sg, 10 * np.log10(Sxx + 1e-10),
                              shading='gouraud', cmap='magma')
            ax.set_title(f"Спектрограмма: {name}")
            ax.set_xlabel("Время (с)")
            ax.set_ylabel("Частота (Гц)")
            ax.set_ylim(0, 5000)
            fig.colorbar(im, ax=ax, label='Мощность (dB)')
        fig.tight_layout()
        tk.Label(plot_container, text="Спектрограммы", bg="white", font=("Arial", 12, "bold")).pack(pady=5)
        canvas = FigureCanvasTkAgg(fig, master=plot_container)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def play_current():
        if signals: play_wave(list(signals.values())[0])

    tk.Button(btn_container, text=" Загрузить WAV", command=load_files, width=15).pack(side="left", padx=5)
    tk.Button(btn_container, text=" Спектр", command=show_spectrum, width=15).pack(side="left", padx=5)
    tk.Button(btn_container, text=" Интегральный", command=show_integral, width=15).pack(side="left", padx=5)
    tk.Button(btn_container, text=" Спектрограмма", command=show_spectrogram, width=15).pack(side="left", padx=5)
    tk.Button(btn_container, text=" Слушать", command=play_current, width=15, bg="#2ecc71", fg="white").pack(side="left", padx=5)
    tk.Button(btn_container, text=" Стоп", command=stop_audio, width=15, bg="#e74c3c", fg="white").pack(side="left", padx=5)