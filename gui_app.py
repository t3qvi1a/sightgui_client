import tkinter as tk
from tkinter import ttk
import threading
import sys
import ctypes
import platform

from agent_core import run_agent

class ModernSearchWindow(tk.Tk):
    def __init__(self):
        super().__init__()

        # 窗口基础设置
        self.overrideredirect(True)
        self.geometry("600x150")
        self.attributes("-topmost", True)
        self.attributes("-transparentcolor", "#2b2b2b") 
        self.configure(bg="#2b2b2b")

        self._offset_x = 0
        self._offset_y = 0
        self.placeholder_text = "请输入指令"

        # 主画布
        self.canvas = tk.Canvas(
            self, bg="#2b2b2b", highlightthickness=0, width=600, height=150
        )
        self.canvas.pack(fill="both", expand=True)

        self.setup_ui()
        self.bind_events()

    def setup_ui(self):
        self._draw_main_panel()
        
        # 输入框背景
        self.entry_bg = self._create_rounded_rect(30, 50, 420, 100, 20, fill="#252525", outline="#3d3d3d", width=1)
        
        self.entry = tk.Entry(
            self,
            font=("Segoe UI", 13),
            bg="#252525",
            fg="#ffffff",
            insertbackground="#ffffff",
            bd=0,
            highlightthickness=0
        )
        self.entry.place(x=45, y=63, width=360, height=25)

        self.canvas.create_text(
            300, 120,  # 居中，位于输入框下方
            text="戈鑫琰 冯晟轩",
            fill="#6f6f6f",
            font=("Segoe UI", 10)
        )
        
        # 初始化占位符
        self.entry.insert(0, self.placeholder_text)
        self.entry.bind("<FocusIn>", lambda e: self._handle_placeholder("in"))
        self.entry.bind("<FocusOut>", lambda e: self._handle_placeholder("out"))

        # 按钮
        self.run_btn = self.create_styled_button(x=450, y=52, main_color="#4caf50", glow_color="#2e7d32", text="▶", command=self.on_run)
        self.close_btn = self.create_styled_button(x=520, y=52, main_color="#e53935", glow_color="#b71c1c", text="✕", command=self.exit_app)

    def _draw_main_panel(self):
        self._create_rounded_rect(5, 5, 595, 145, 30, fill="#121212", outline="#333333", width=2)
        self.canvas.create_line(40, 7, 560, 7, fill="#444444")
        self.canvas.create_text(
            300, 22,  # 水平居中
            text="面向 GUI 截图的元素结构化抽取系统",
            fill="#bdbdbd",
            font=("Segoe UI", 11, "bold")
        )

    def create_styled_button(self, x, y, main_color, glow_color, text, command):
        btn_canvas = tk.Canvas(self, width=60, height=60, bg="#121212", highlightthickness=0)
        btn_canvas.place(x=x, y=y)
        btn_canvas.create_oval(2, 2, 48, 48, outline=glow_color, width=2)
        btn_canvas.create_oval(5, 5, 45, 45, fill=main_color, outline="")
        btn_canvas.create_text(25, 25, text=text, fill="white", font=("Segoe UI", 14, "bold"))
        
        btn_canvas.bind("<Enter>", lambda e: btn_canvas.move("all", 0, -2))
        btn_canvas.bind("<Leave>", lambda e: btn_canvas.move("all", 0, 2))
        btn_canvas.bind("<Button-1>", lambda e: command())
        return btn_canvas

    def _create_rounded_rect(self, x1, y1, x2, y2, r, **kwargs):
        points = [x1+r, y1, x1+r, y1, x2-r, y1, x2-r, y1, x2, y1, x2, y1+r, x2, y1+r, x2, y2-r, x2, y2-r, x2, y2, x2-r, y2, x2-r, y2, x1+r, y2, x1+r, y2, x1, y2, x1, y2-r, x1, y2-r, x1, y1+r, x1, y1+r, x1, y1]
        return self.canvas.create_polygon(points, smooth=True, **kwargs)

    def _handle_placeholder(self, mode):
        val = self.entry.get()
        if mode == "in" and val == self.placeholder_text:
            self.entry.delete(0, tk.END)
        elif mode == "out" and not val.strip():
            self.entry.insert(0, self.placeholder_text)

    def bind_events(self):
        self.canvas.bind("<ButtonPress-1>", self.start_move)
        self.canvas.bind("<B1-Motion>", self.do_move)
        self.bind("<Escape>", lambda e: self.exit_app())
        self.entry.bind("<Return>", lambda e: self.on_run())
        self.entry.bind("<KP_Enter>", lambda e: self.on_run())

    def start_move(self, event):
        self._offset_x = event.x
        self._offset_y = event.y

    def do_move(self, event):
        x = self.winfo_pointerx() - self._offset_x
        y = self.winfo_pointery() - self._offset_y
        self.geometry(f"+{x}+{y}")

    def on_run(self):
        user_target = self.entry.get().strip()
        if not user_target or user_target == self.placeholder_text:
            return
        self.withdraw()
        threading.Thread(target=self.run_and_restore, args=(user_target,), daemon=True).start()

    def run_and_restore(self, user_target):
        try: 
            run_agent(user_target)
        finally:
            self.after(0, self._reset_and_show)

    def _reset_and_show(self):
        """重置输入框并显示窗口"""
        self.entry.delete(0, tk.END)
        self.entry.insert(0, self.placeholder_text)
        self.deiconify()
        self.entry.focus_set()

    def exit_app(self):
        self.destroy()
        sys.exit(0)

if __name__ == "__main__":
    try:
        if platform.system() == "Windows":
            ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except Exception:
        pass

    app = ModernSearchWindow()
    app.mainloop()
