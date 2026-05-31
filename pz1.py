import tkinter as tk
from matplotlib.figure import Figure
from thinkdsp import CosSignal, SinSignal
from utils import embed_plot, play_wave

def setup_ui(parent, on_back):
    tk.Label(parent, text="ПЗ1: Сигналы, сегменты, спектры", font=("Arial", 14, "bold"), bg="#ecf0f1").pack(pady=10)
    tk.Button(parent, text="← Назад", command=on_back, bg="#e74c3c", fg="white").pack(anchor="w", padx=10)

    plot_frame = tk.Frame(parent, bg="white")
    plot_frame.pack(fill="both", expand=True, padx=10, pady=10)

    fig = Figure(figsize=(10, 8))
    embed_plot(fig, plot_frame)
    ax = fig.subplots(2, 2)

    def run():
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

        ax[0,0].plot(wave.ts, wave.ys); ax[0,0].set_title("Сумма (norm+apodize)")
        ax[0,1].plot(seg.ts, seg.ys); ax[0,1].set_title("Сегмент 0.01с")
        ax[1,0].plot(spec.fs, spec.amps); ax[1,0].set_title("Спектр сегмента")
        ax[1,1].plot(wave_filt.ts, wave_filt.ys); ax[1,1].set_title("После low_pass(500Hz)")
        for a in ax.flat: a.grid(True); a.set_xlabel("t (с)" if "Сегмент" not in a.get_title() else "f (Гц)")
        fig.canvas.draw()
        play_wave(wave_filt)

    tk.Button(parent, text="Построить графики и слушать", command=run, font=("Arial", 12)).pack(pady=10)