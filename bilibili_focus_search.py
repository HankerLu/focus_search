import tkinter as tk
import webbrowser
import urllib.parse
from tkinter import messagebox

def search_bilibili(event=None):
    """获取输入内容并打开Bilibili搜索结果页"""
    query = entry.get().strip()
    
    if not query:
        return

    # 对查询内容进行URL编码（处理空格和特殊字符）
    encoded_query = urllib.parse.quote_plus(query)
    search_url = f"https://search.bilibili.com/all?keyword={encoded_query}"
    
    # 打开默认浏览器
    webbrowser.open(search_url)
    
    # 搜索后可选操作：清空输入框
    entry.delete(0, tk.END)

def center_window(window, width=500, height=150):
    """将窗口居中显示"""
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    x = (screen_width - width) // 2
    y = (screen_height - height) // 2
    window.geometry(f'{width}x{height}+{x}+{y}')

# 创建主窗口
root = tk.Tk()
root.title("Bilibili 专注搜索")

# 设置窗口居中
center_window(root)

# 创建并配置主框架（增加内边距）
frame = tk.Frame(root, padx=20, pady=20)
frame.pack(expand=True, fill='both')

# 说明标签
label = tk.Label(frame, text="请输入关键词直接搜索，跳过推荐页干扰：", font=("Arial", 14))
label.pack(pady=(0, 10))

# 输入框
entry = tk.Entry(frame, font=("Arial", 16), width=40)
entry.pack(pady=5)
# 绑定回车键，按下回车直接搜索
entry.bind('<Return>', search_bilibili)
# 程序启动时自动聚焦到输入框
entry.focus_set()

# 搜索按钮 - B站粉色 #FB7299
search_btn = tk.Button(frame, text="搜索 (Enter)", command=search_bilibili, font=("Arial", 14), bg="#FB7299", fg="black")
search_btn.pack(pady=10)

# 运行主循环
root.mainloop()

