import tkinter as tk
import webbrowser
import urllib.parse
from tkinter import messagebox

class FocusSearchApp:
    def __init__(self, root):
        self.root = root
        self.root.title("全能专注搜索")
        self.center_window(600, 250)
        
        # 主容器
        main_frame = tk.Frame(root, padx=30, pady=30)
        main_frame.pack(expand=True, fill='both')
        
        # 1. 输入区域
        input_label = tk.Label(main_frame, text="请输入关键词：", font=("Arial", 14))
        input_label.pack(anchor="w", pady=(0, 5))
        
        self.entry = tk.Entry(main_frame, font=("Arial", 18))
        self.entry.pack(fill="x", pady=(0, 20))
        self.entry.focus_set() # 自动聚焦
        
        # 绑定回车键默认行为（默认搜索第一个平台，或上一次使用的平台）
        # 这里默认绑定到 YouTube (第一个按钮)
        self.entry.bind('<Return>', lambda event: self.search_youtube())

        # 2. 平台按钮区域
        btn_frame = tk.Frame(main_frame)
        btn_frame.pack(fill="x")
        
        # 配置网格列宽均匀
        for i in range(4):
            btn_frame.columnconfigure(i, weight=1)
        
        # 按钮配置
        platforms = [
            ("YouTube", "#FF0000", "white", self.search_youtube, "Enter"),
            ("Bilibili", "#FB7299", "black", self.search_bilibili, "Alt+B"),
            ("小红书", "#FF2442", "white", self.search_xiaohongshu, "Alt+X"),
            ("抖音", "#FE2C55", "white", self.search_douyin, "Alt+D")
        ]
        
        for idx, (name, bg, fg, func, shortcut) in enumerate(platforms):
            btn = tk.Button(
                btn_frame,
                text=name,
                font=("Arial", 14, "bold"),
                bg=bg,
                fg=fg,
                command=func,
                height=2
            )
            # 按钮间距
            pad_left = 0 if idx == 0 else 5
            pad_right = 0 if idx == 3 else 5
            
            btn.grid(row=0, column=idx, sticky="ew", padx=(pad_left, pad_right))
            
            # (可选) 如果需要绑定快捷键，可以在这里添加 root.bind(...)
            # 例如: 
            # if idx == 0: self.root.bind('<Return>', lambda e: func())

    def center_window(self, width, height):
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        self.root.geometry(f'{width}x{height}+{x}+{y}')

    def get_query(self):
        return self.entry.get().strip()

    def clear_entry(self):
        self.entry.delete(0, tk.END)

    # --- 搜索逻辑 ---

    def search_youtube(self):
        query = self.get_query()
        if not query: return
        
        encoded = urllib.parse.quote_plus(query)
        url = f"https://www.youtube.com/results?search_query={encoded}"
        webbrowser.open(url)
        self.clear_entry()

    def search_bilibili(self):
        query = self.get_query()
        if not query: return
        
        encoded = urllib.parse.quote_plus(query)
        url = f"https://search.bilibili.com/all?keyword={encoded}"
        webbrowser.open(url)
        self.clear_entry()

    def search_xiaohongshu(self):
        query = self.get_query()
        if not query: return
        
        encoded = urllib.parse.quote_plus(query)
        url = f"https://www.xiaohongshu.com/search_result?keyword={encoded}"
        webbrowser.open(url)
        self.clear_entry()

    def search_douyin(self):
        query = self.get_query()
        if not query: return
        
        encoded = urllib.parse.quote(query)
        url = f"https://www.douyin.com/search/{encoded}?source=normal_search&type=video"
        webbrowser.open(url)
        self.clear_entry()

if __name__ == "__main__":
    root = tk.Tk()
    app = FocusSearchApp(root)
    root.mainloop()
