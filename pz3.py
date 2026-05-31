import tkinter as tk
from tkinter import messagebox
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from thinkdsp import CosSignal, SinSignal
from utils import play_wave, stop_audio

def setup_ui(parent, on_back):
    tk.Label(parent, text="ПЗ3: Сложный сигнал и stretch", font=("Arial", 14, "bold"), bg="#ecf0f1").pack(pady=10)
    tk.Button(parent, text="<- Назад", command=on_back, bg="#e74c3c", fg="white").pack(anchor="w", padx=10)

    btn_container = tk.Frame(parent, bg="#ecf0f1")
    btn_container.pack(fill="x", padx=10, pady=10)
    plot_container = tk.Frame(parent, bg="#ecf0f1")
    plot_container.pack(fill="both", expand=True)

    wave_orig = [None]

    def generate():
        sig = CosSignal(440) + SinSignal(880) + CosSignal(1000)
        wave_orig[0] = sig.make_wave(duration=2.0, framerate=44100)
        spec = wave_orig[0].make_spectrum()

        for w in plot_container.winfo_children(): w.destroy()
        
        fig = Figure(figsize=(10, 7))
        ax1 = fig.add_subplot(211)
        ax2 = fig.add_subplot(212)
        
        # График сигнала
        end_idx = int(0.01 * wave_orig[0].framerate)
        ax1.plot(wave_orig[0].ts[:end_idx], wave_orig[0].ys[:end_idx], linewidth=0.5)
        ax1.set_title("Сложный сигнал (440 + 880 + 1000 Гц)")
        ax1.set_xlabel("Время (с)")
        ax1.set_ylabel("Амплитуда")
        ax1.grid(True)
        
        # График спектра (ИСПРАВЛЕНО: прямой вызов ax.plot)
        idx = min(range(len(spec.fs)), key=lambda k: abs(spec.fs[k] - 2000))
        ax2.plot(spec.fs[:idx], spec.amps[:idx])
        ax2.set_title("Спектр сложного сигнала (до 2000 Гц)")
        ax2.set_xlabel("Частота (Гц)")
        ax2.set_ylabel("Амплитуда")
        ax2.grid(True)
        
        fig.tight_layout()
        tk.Label(plot_container, text="ПЗ3: Сигнал и спектр", bg="white", font=("Arial", 12, "bold")).pack(pady=5)
        canvas = FigureCanvasTkAgg(fig, master=plot_container)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def play_stretch(factor):
        if not wave_orig[0]:
            messagebox.showwarning("Внимание", "Сначала сгенерируйте сигнал!")
            return
        w = wave_orig[0].copy()
        w.ts /= factor
        w.framerate *= factor
        play_wave(w)

    tk.Button(btn_container, text="Генерировать", command=generate, width=15).pack(side="left", padx=5)
    tk.Button(btn_container, text="Слушать оригинал", command=lambda: play_wave(wave_orig[0]) if wave_orig[0] else None, width=15, bg="#2ecc71", fg="white").pack(side="left", padx=5)
    tk.Button(btn_container, text="Замедлить (0.5x)", command=lambda: play_stretch(0.5), width=15).pack(side="left", padx=5)
    tk.Button(btn_container, text="Ускорить (2.0x)", command=lambda: play_stretch(2.0), width=15).pack(side="left", padx=5)
    tk.Button(btn_container, text="Стоп", command=stop_audio, width=15, bg="#e74c3c", fg="white").pack(side="left", padx=5)