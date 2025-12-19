import tkinter as tk
import webbrowser
import urllib.parse
from tkinter import messagebox

def search_xiaohongshu(event=None):
    """获取输入内容并打开小红书搜索结果页"""
    query = entry.get().strip()
    
    if not query:
        return

    # 对查询内容进行URL编码
    encoded_query = urllib.parse.quote_plus(query)
    # 小红书网页版搜索链接
    search_url = f"https://www.xiaohongshu.com/search_result?keyword={encoded_query}"
    
    # 打开默认浏览器
    webbrowser.open(search_url)
    
    # 搜索后清空输入框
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
root.title("小红书 专注搜索")

# 设置窗口居中
center_window(root)

# 创建并配置主框架
frame = tk.Frame(root, padx=20, pady=20)
frame.pack(expand=True, fill='both')

# 说明标签
label = tk.Label(frame, text="请输入关键词直接搜索，跳过推荐页干扰：", font=("Arial", 14))
label.pack(pady=(0, 10))

# 输入框
entry = tk.Entry(frame, font=("Arial", 16), width=40)
entry.pack(pady=5)
# 绑定回车键
entry.bind('<Return>', search_xiaohongshu)
# 自动聚焦
entry.focus_set()

# 搜索按钮 - 小红书品牌色 #FF2442
search_btn = tk.Button(frame, text="搜索 (Enter)", command=search_xiaohongshu, font=("Arial", 14), bg="#FF2442", fg="white") # 小红书红背景，白字更清晰
search_btn.pack(pady=10)

# 运行主循环
root.mainloop()

