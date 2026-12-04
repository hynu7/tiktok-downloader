import threading
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox

import yt_dlp


class App:
    def __init__(self, root):
        self.root = root
        root.title("تنزيل تيك توك")
        root.geometry("520x240")
        self.folder = str(Path.home() / "Downloads")

        tk.Label(root, text="الصق رابط الفيديو:").pack(pady=(15, 5))
        self.url = tk.Entry(root, width=60)
        self.url.pack()

        self.folder_label = tk.Label(root, text="الحفظ في: " + self.folder)
        self.folder_label.pack(pady=8)
        tk.Button(root, text="غيّر المجلد", command=self.pick).pack()

        self.btn = tk.Button(root, text="تنزيل", command=self.start)
        self.btn.pack(pady=12)
        self.status = tk.Label(root, text="")
        self.status.pack()

    def pick(self):
        f = filedialog.askdirectory()
        if f:
            self.folder = f
            self.folder_label.config(text="الحفظ في: " + f)

    def start(self):
        link = self.url.get().strip()
        if not link:
            messagebox.showwarning("تنبيه", "الصق الرابط أول")
            return
        self.btn.config(state="disabled")
        self.status.config(text="جاري التنزيل...")
        threading.Thread(target=self.download, args=(link,), daemon=True).start()

    def download(self, link):
        opts = {
            "outtmpl": str(Path(self.folder) / "%(title).80s.%(ext)s"),
            "format": "best",
"format_sort": ["res", "br"],
            "quiet": True,
        }
        try:
            with yt_dlp.YoutubeDL(opts) as ydl:
                ydl.download([link])
            self.finish("تم التنزيل ✅")
        except Exception as e:
            self.finish("صار خطأ: " + str(e)[:120])

    def finish(self, msg):
        self.root.after(0, lambda: (self.status.config(text=msg),
                                    self.btn.config(state="normal")))


root = tk.Tk()
App(root)
root.mainloop()
