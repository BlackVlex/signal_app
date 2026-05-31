import os, numpy as np, tempfile, threading, winsound, wave, tkinter as tk
from tkinter import filedialog, messagebox
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

class AudioPlayer:
    def __init__(self): self.is_playing = False; self.tmp_file = None
    def play(self, wave_obj):
        if self.is_playing: self.stop()
        audio_data = ((wave_obj.ys + 1) * 127.5).astype(np.uint8)
        sr = int(wave_obj.framerate)
        self.tmp_file = tempfile.mktemp(suffix='.wav')
        try:
            with wave.open(self.tmp_file, 'wb') as wf:
                wf.setnchannels(1); wf.setsampwidth(1); wf.setframerate(sr)
                wf.writeframes(audio_data.tobytes())
            def _thread():
                try:
                    self.is_playing = True
                    winsound.PlaySound(self.tmp_file, winsound.SND_FILENAME | winsound.SND_ASYNC)
                    import time; time.sleep(len(audio_data)/sr + 0.1)
                finally: self.is_playing = False; self._cleanup()
            threading.Thread(target=_thread, daemon=True).start()
        except Exception as e: messagebox.showerror("Audio Error", str(e)); self._cleanup()
    def stop(self):
        if self.is_playing: winsound.PlaySound(None, 0); self.is_playing = False; self._cleanup()
    def _cleanup(self):
        try: os.unlink(self.tmp_file)
        except: pass

audio_player = AudioPlayer()
def play_wave(w): audio_player.play(w)
def stop_audio(): audio_player.stop()
def load_wav_files(): return list(filedialog.askopenfilenames(filetypes=[("WAV files", "*.wav")]))

def create_plot_frame(parent, title_text, plot_func):
    """Удаляет старые графики и создаёт новый фрейм снизу. 100% надёжно."""
    for w in parent.winfo_children():
        if hasattr(w, '_is_plot_frame'): w.destroy()

    frame = tk.Frame(parent, bg="white")
    frame._is_plot_frame = True
    frame.pack(fill="both", expand=True, padx=10, pady=10)

    tk.Label(frame, text=title_text, bg="white", font=("Arial", 12, "bold")).pack(pady=5)

    fig = Figure(figsize=(9, 4), dpi=100)
    ax = fig.add_subplot(111)
    try:
        plot_func(fig, ax)
        fig.tight_layout()
        canvas = FigureCanvasTkAgg(fig, master=frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)
    except Exception as e:
        tk.Label(frame, text=f"❌ Ошибка построения: {e}", fg="red", bg="white", font=("Arial", 10)).pack(expand=True)
        import traceback; traceback.print_exc()
    return frame