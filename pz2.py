import tkinter as tk
from matplotlib.figure import Figure
from thinkdsp import read_wave
from utils import embed_plot, play_wave, load_wav_files

def setup_ui(parent, on_back):
    tk.Label(parent, text="ПЗ2: Обработка WAV файлов (сложение, нормализация)", font=("Arial", 14, "bold"), bg="#ecf0f1").pack(pady=10)
    tk.Button(parent, text="← Назад", command=on_back, bg="#e74c3c", fg="white").pack(anchor="w", padx=10)

    plot_frame = tk.Frame(parent, bg="white")
    plot_frame.pack(fill="both", expand=True, padx=10, pady=10)
    fig = Figure(figsize=(10, 6))
    canvas = embed_plot(fig, plot_frame)
    ax = fig.add_subplot(111)

    loaded_waves = []
    status_var = tk.StringVar(value="Файлы не выбраны")
    tk.Label(parent, textvariable=status_var, bg="#ecf0f1").pack()

    def load_files():
        paths = load_wav_files()
        if len(paths) < 2:
            tk.messagebox.showwarning("Внимание", "Выберите минимум 2 файла!")
            return
        loaded_waves.clear()
        try:
            w1 = read_wave(paths[0])
            w2 = read_wave(paths[1])
            if w1.framerate != w2.framerate:
                tk.messagebox.showerror("Ошибка", f"Частоты не совпадают!\n{w1.framerate} vs {w2.framerate}")
                return
            loaded_waves.extend([w1, w2])
            status_var.set(f"Загружены: {len(paths)} файлов")
            ax.clear()
            ax.set_title("Файлы загружены. Нажмите 'Сложить'.")
            fig.canvas.draw()
        except Exception as e:
            tk.messagebox.showerror("Ошибка", str(e))

    def process():
        if len(loaded_waves) < 2:
            tk.messagebox.showwarning("Внимание", "Сначала загрузите файлы!")
            return
        w1, w2 = loaded_waves
        min_len = min(len(w1.ys), len(w2.ys))
        
        # Сложение
        ys_sum = w1.ys[:min_len] + w2.ys[:min_len]
        wave_sum = w1.copy()
        wave_sum.ys = ys_sum
        wave_sum.ts = w1.ts[:min_len]
        
        # Обработка
        wave_sum.normalize()
        wave_sum.apodize()
        
        # График
        ax.clear()
        ax.plot(wave_sum.ts, wave_sum.ys, linewidth=0.5)
        ax.set_title("Сумма WAV + normalize/apodize")
        ax.set_xlabel("Время (с)")
        ax.set_ylabel("Амплитуда")
        ax.grid(True)
        fig.canvas.draw()
        
        # Воспроизведение
        play_wave(wave_sum)

    btn_frame = tk.Frame(parent, bg="#ecf0f1")
    btn_frame.pack(pady=10)
    tk.Button(btn_frame, text="1. Загрузить WAV", command=load_files, font=("Arial", 12)).pack(side="left", padx=10)
    tk.Button(btn_frame, text="2. Сложить и слушать", command=process, font=("Arial", 12)).pack(side="left", padx=10)