import tkinter as tk
from tkinter import messagebox
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from thinkdsp import SquareSignal, TriangleSignal
from utils import play_wave, stop_audio

def setup_ui(parent, on_back):
    tk.Label(parent, text="ПЗ4: Наложение частот и постоянная составляющая", 
             font=("Arial", 14, "bold"), bg="#ecf0f1").pack(pady=10)
    tk.Button(parent, text="<- Назад", command=on_back, bg="#e74c3c", fg="white").pack(anchor="w", padx=10)

    # Пояснение для пользователя
    info_text = "1. Эффект наложения частот: возникает, когда частота сигнала превышает половину частоты дискретизации.\n" + \
                "2. Постоянная составляющая (DC): сдвиг сигнала по вертикали, средняя величина за период."
    tk.Label(parent, text=info_text, bg="#ecf0f1", font=("Arial", 9), justify="left").pack(padx=10, pady=5)

    btn_container = tk.Frame(parent, bg="#ecf0f1")
    btn_container.pack(fill="x", padx=10, pady=10)
    plot_container = tk.Frame(parent, bg="#ecf0f1")
    plot_container.pack(fill="both", expand=True)

    current_wave = [None]

    def task1_aliasing():
        # Прямоугольный сигнал 1100 Гц при частоте дискретизации 10000 Гц
        # Частота Найквиста = 5000 Гц, поэтому 1100 Гц должно отображаться корректно,
        # но гармоники прямоугольного сигнала (3300, 5500, ...) вызывают наложение
        sq = SquareSignal(freq=1100)
        wave = sq.make_wave(duration=0.02, framerate=10000)
        spec = wave.make_spectrum()
        current_wave[0] = wave

        for w in plot_container.winfo_children(): w.destroy()
        fig = Figure(figsize=(10, 4))
        ax = fig.add_subplot(111)
        
        # Прямая отрисовка спектра (без spec.plot)
        idx = min(range(len(spec.fs)), key=lambda k: abs(spec.fs[k] - 5000))
        ax.plot(spec.fs[:idx], spec.amps[:idx])
        
        ax.set_title("Спектр: наложение частот при дискретизации 10 кГц")
        ax.set_xlabel("Частота (Гц)")
        ax.set_ylabel("Амплитуда")
        ax.grid(True)
        tk.Label(plot_container, text="ПЗ4: Эффект наложения частот", bg="white", font=("Arial", 12, "bold")).pack(pady=5)
        canvas = FigureCanvasTkAgg(fig, master=plot_container)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def task2_dc():
        # Эксперимент с постоянной составляющей (DC offset)
        tri = TriangleSignal(freq=440)
        wave = tri.make_wave(duration=0.01, framerate=11025)
        spec = wave.make_spectrum()
        
        # Модифицируем нулевую частоту (постоянную составляющую)
        spec_mod = spec.copy()
        spec_mod.hs[0] = 100  # Добавляем сильный сдвиг по вертикали
        wave_mod = spec_mod.make_wave()
        current_wave[0] = wave_mod

        for w in plot_container.winfo_children(): w.destroy()
        fig = Figure(figsize=(10, 4))
        ax1 = fig.add_subplot(121)
        ax1.plot(wave.ts, wave.ys)
        ax1.set_title("Оригинал (среднее ≈ 0)")
        ax1.grid(True)
        ax2 = fig.add_subplot(122)
        ax2.plot(wave_mod.ts, wave_mod.ys)
        ax2.set_title("С добавленной постоянной составляющей")
        ax2.grid(True)
        fig.tight_layout()
        tk.Label(plot_container, text="ПЗ4: Постоянная составляющая (DC)", bg="white", font=("Arial", 12, "bold")).pack(pady=5)
        canvas = FigureCanvasTkAgg(fig, master=plot_container)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def play_current():
        if current_wave[0]: play_wave(current_wave[0])

    tk.Button(btn_container, text="1. Наложение частот", command=task1_aliasing, width=20).pack(side="left", padx=5)
    tk.Button(btn_container, text="2. Постоянная составляющая", command=task2_dc, width=20).pack(side="left", padx=5)
    tk.Button(btn_container, text="Слушать", command=play_current, width=15, bg="#2ecc71", fg="white").pack(side="left", padx=5)
    tk.Button(btn_container, text="Стоп", command=stop_audio, width=15, bg="#e74c3c", fg="white").pack(side="left", padx=5)