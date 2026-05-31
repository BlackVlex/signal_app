import tkinter as tk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from thinkdsp import CosSignal, SinSignal
from utils import play_wave, stop_audio

def setup_ui(parent, on_back):
    tk.Label(parent, text="ПЗ1: Сигналы, сегменты, спектры", font=("Arial", 14, "bold"), bg="#ecf0f1").pack(pady=10)
    tk.Button(parent, text="<- Назад", command=on_back, bg="#e74c3c", fg="white").pack(anchor="w", padx=10)

    btn_container = tk.Frame(parent, bg="#ecf0f1")
    btn_container.pack(fill="x", padx=10, pady=10)
    plot_container = tk.Frame(parent, bg="#ecf0f1")
    plot_container.pack(fill="both", expand=True)

    current_wave = [None]

    def build():
        cos_s = CosSignal(440)
        sin_s = SinSignal(880)
        mix = cos_s + sin_s
        wave = mix.make_wave(duration=0.02, framerate=11025)
        wave.normalize()
        wave.apodize()
        seg = wave.segment(start=0, duration=0.01)
        spec = seg.make_spectrum()
        spec_low = spec.copy()
        spec_low.low_pass(cutoff=500)
        wave_filt = spec_low.make_wave()
        current_wave[0] = wave_filt

        for w in plot_container.winfo_children(): w.destroy()

        fig = Figure(figsize=(10, 8))
        axes = fig.subplots(2, 2)
        axes[0,0].plot(wave.ts, wave.ys)
        axes[0,0].set_title("Сумма (norm+apodize)")
        axes[0,1].plot(seg.ts, seg.ys)
        axes[0,1].set_title("Сегмент 0.01с")
        axes[1,0].plot(spec.fs, spec.amps)
        axes[1,0].set_title("Спектр сегмента")
        axes[1,0].set_xlabel("f (Гц)")
        axes[1,1].plot(wave_filt.ts, wave_filt.ys)
        axes[1,1].set_title("После low_pass(500Hz)")
        for a in axes.flat: a.grid(True)
        fig.tight_layout()

        tk.Label(plot_container, text="ПЗ1: Графики", bg="white", font=("Arial", 12, "bold")).pack(pady=5)
        canvas = FigureCanvasTkAgg(fig, master=plot_container)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def play_current():
        if current_wave[0]: play_wave(current_wave[0])

    tk.Button(btn_container, text="Построить графики", command=build, width=15).pack(side="left", padx=5)
    tk.Button(btn_container, text="Слушать", command=play_current, width=15, bg="#2ecc71", fg="white").pack(side="left", padx=5)
    tk.Button(btn_container, text="Стоп", command=stop_audio, width=15, bg="#e74c3c", fg="white").pack(side="left", padx=5)