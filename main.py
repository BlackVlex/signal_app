import tkinter as tk
import importlib

class MainApp:
    def __init__(self, root):
        self.root = root
        self.root.title("ЦОС: Практические работы")
        self.root.geometry("1000x700")
        self.current_frame = None

        # Боковое меню
        sidebar = tk.Frame(root, bg="#2c3e50", width=180)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        tk.Label(sidebar, text="Меню ПЗ", bg="#2c3e50", fg="white", font=("Arial", 14, "bold")).pack(pady=20)
        for i in range(1, 11):
            tk.Button(sidebar, text=f"ПЗ {i}", command=lambda idx=i: self.open_pz(idx),
                      bg="#34495e", fg="white", font=("Arial", 12), width=15).pack(pady=4)

        # Область контента
        self.content = tk.Frame(root, bg="#ecf0f1")
        self.content.pack(side="right", fill="both", expand=True)
        tk.Label(self.content, text="Выберите практическую работу в меню слева", 
                 bg="#ecf0f1", font=("Arial", 16)).pack(expand=True)

    def open_pz(self, num):
        if self.current_frame:
            self.current_frame.destroy()
        self.current_frame = tk.Frame(self.content, bg="#ecf0f1")
        self.current_frame.pack(fill="both", expand=True)

        try:
            module = importlib.import_module(f"pz{num}")
            module.setup_ui(self.current_frame, on_back=self.clear_content)
        except Exception as e:
            tk.Label(self.current_frame, text=f"Ошибка загрузки ПЗ{num}:\n{e}", 
                     bg="#ecf0f1", fg="red", font=("Arial", 12)).pack(expand=True)

    def clear_content(self):
        if self.current_frame:
            self.current_frame.destroy()
            self.current_frame = None
        tk.Label(self.content, text="Выберите практическую работу в меню слева", 
                 bg="#ecf0f1", font=("Arial", 16)).pack(expand=True)

if __name__ == "__main__":
    root = tk.Tk()
    app = MainApp(root)
    root.mainloop()