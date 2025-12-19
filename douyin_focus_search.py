import tkinter as tk
import webbrowser
import urllib.parse
from tkinter import messagebox

def search_douyin(event=None):
    """获取输入内容并打开抖音搜索结果页"""
    query = entry.get().strip()
    
    if not query:
        return

    # 对查询内容进行URL编码（使用quote将空格转为%20，适应抖音规则）
    encoded_query = urllib.parse.quote(query)
    # 抖音网页版搜索链接，添加source参数模拟正常搜索
    search_url = f"https://www.douyin.com/search/{encoded_query}?source=normal_search&type=video"
    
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
root.title("抖音 专注搜索")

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
entry.bind('<Return>', search_douyin)
# 自动聚焦
entry.focus_set()

# 搜索按钮 - 抖音品牌色 #FE2C55 (故障风红)
# 也可以考虑黑色背景白色文字，但红色更醒目
search_btn = tk.Button(frame, text="搜索 (Enter)", command=search_douyin, font=("Arial", 14), bg="#FE2C55", fg="white")
# Mac上tk.Button的背景色可能不生效，如果需要完美效果可能需要ttk或tkmacosx，但这里保持简单一致
search_btn.pack(pady=10)

# 运行主循环
root.mainloop()

