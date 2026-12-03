import tkinter as tk
import tkinter.messagebox as messagebox

import tools

view = tk.Tk()
view.title("My Application")
view.geometry("800x600")

# 创建一个框架用于放置按钮
button_frame = tk.Frame(view)
button_frame.pack(anchor='nw')  # 放置在左上角

# 创建一个字典用于存储不同的界面
pages = {}

# 创建一个函数用于切换界面
def show_page(page_name):
    for page in pages.values():
        page.pack_forget()  # 隐藏所有界面
    pages[page_name].pack(fill=tk.BOTH, expand=True)  # 显示指定界面

# 创建按钮
button_names = ["Modbus配置", "界面2", "界面3"]
for name in button_names:
    button = tk.Button(button_frame, text=name, command=lambda n=name: show_page(n))
    button.pack(side=tk.LEFT, pady=10, padx=5)

# 创建不同的界面
for name in button_names:
    page = tk.Frame(view)
    pages[name] = page
    if name == "Modbus配置":
        # Modbus配置界面内容
        label = tk.Label(page, text="这里是Modbus配置界面")
        label.pack(pady=20)
    elif name == "界面2":
        # 界面2内容
        label = tk.Label(page, text="这里是界面2")
        label.pack(pady=20)
    elif name == "界面3":
        # 界面3内容
        label = tk.Label(page, text="这里是界面3")
        label.pack(pady=20)

show_page("Modbus配置")

view.mainloop()