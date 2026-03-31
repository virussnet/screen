import os
import tkinter as tk
from tkinter import messagebox, filedialog
from datetime import datetime
from PIL import ImageGrab

class ScreenshotApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Скриншоты")
        self.root.geometry("300x150")
        self.root.resizable(False, False)

        # Папка для сохранения (по умолчанию)
        self.save_dir = os.path.join(os.path.expanduser("~"), "Screenshots")
        os.makedirs(self.save_dir, exist_ok=True)

        # Интерфейс
        self.label_dir = tk.Label(root, text=f"Папка: {self.save_dir}")
        self.label_dir.pack(pady=10)

        self.btn_screenshot = tk.Button(
            root,
            text="Сделать скриншот",
            command=self.take_screenshot,
            width=20,
            height=2,
            bg="#4CAF50",
            fg="white"
        )
        self.btn_screenshot.pack(pady=10)

        self.btn_change_dir = tk.Button(
            root,
            text="Сменить папку",
            command=self.change_directory,
            width=20
        )
        self.btn_change_dir.pack(pady=5)

    def take_screenshot(self):
        try:
            # Захват всего экрана
            screenshot = ImageGrab.grab()
            # Формирование имени файла
            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            filename = f"screenshot_{timestamp}.png"
            filepath = os.path.join(self.save_dir, filename)
            # Сохранение
            screenshot.save(filepath, "PNG")
            messagebox.showinfo("Успех", f"Скриншот сохранён:\n{filepath}")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось сохранить скриншот:\n{str(e)}")

    def change_directory(self):
        new_dir = filedialog.askdirectory(initialdir=self.save_dir)
        if new_dir:
            self.save_dir = new_dir
            self.label_dir.config(text=f"Папка: {self.save_dir}")

if __name__ == "__main__":
    root = tk.Tk()
    app = ScreenshotApp(root)
    root.mainloop()