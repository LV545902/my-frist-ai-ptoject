#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
产品介绍小程序
使用tkinter创建交互友好的前端界面
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from PIL import Image, ImageTk
import os

class ProductIntroductionApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PAVAREAl 产品介绍")
        self.root.geometry("900x700")
        self.root.resizable(True, True)
        
        # 设置主题
        self.style = ttk.Style()
        self.style.theme_use("clam")
        
        # 定义颜色方案
        self.colors = {
            "primary": "#2c3e50",
            "secondary": "#3498db",
            "accent": "#e74c3c",
            "background": "#f8f9fa",
            "text": "#343a40",
            "light_text": "#ffffff"
        }
        
        # 配置样式
        self.style.configure("TFrame", background=self.colors["background"])
        self.style.configure("TLabel", background=self.colors["background"], foreground=self.colors["text"])
        self.style.configure("Header.TLabel", font=("Arial", 24, "bold"), foreground=self.colors["primary"])
        self.style.configure("Subheader.TLabel", font=("Arial", 18, "bold"), foreground=self.colors["secondary"])
        self.style.configure("Content.TLabel", font=("Arial", 12), foreground=self.colors["text"])
        self.style.configure("TButton", font=("Arial", 12), padding=10)
        self.style.configure("Primary.TButton", foreground=self.colors["light_text"], background=self.colors["primary"])
        self.style.configure("Secondary.TButton", foreground=self.colors["light_text"], background=self.colors["secondary"])
        
        # 创建主框架
        self.main_frame = ttk.Frame(root)
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # 创建导航栏
        self.create_navigation()
        
        # 创建内容区域
        self.content_frame = ttk.Frame(self.main_frame)
        self.content_frame.pack(fill=tk.BOTH, expand=True, pady=20)
        
        # 产品数据
        self.product_data = {
            "name": "PAVAREAl",
            "description": "PAVAREAl是一款革命性的新产品，专为现代生活设计。它结合了先进技术和优雅设计，为用户提供卓越的体验。",
            "features": [
                "创新设计：简约而不简单的外观设计",
                "卓越性能：采用最新技术，性能出色",
                "用户友好：直观的操作界面，易于使用",
                "高品质材料：选用优质材料，经久耐用",
                "环保理念：符合环保标准，可持续发展"
            ],
            "specifications": {
                "尺寸": "100mm x 50mm x 10mm",
                "重量": "150g",
                "颜色": "黑色、白色、银色",
                "材质": "铝合金 + 玻璃",
                "电池": "5000mAh 锂离子电池",
                "续航": "最长12小时使用时间"
            },
            "image_path": None
        }
        
        # 加载默认图片
        default_image_path = "/Users/mac/Desktop/demo/WechatIMG13.jpg"
        if os.path.exists(default_image_path):
            try:
                with Image.open(default_image_path) as img:
                    img.verify()  # 验证图片文件
                self.product_data["image_path"] = default_image_path
            except Exception as e:
                print(f"无法加载默认图片: {e}")
        
        # 如果默认图片加载失败，尝试加载其他可能的图片
        if not self.product_data["image_path"]:
            other_image_path = "/Users/mac/Desktop/demo/PAVAREAl.photo"
            if os.path.exists(other_image_path):
                try:
                    with Image.open(other_image_path) as img:
                        img.verify()  # 验证图片文件
                    self.product_data["image_path"] = other_image_path
                except Exception as e:
                    print(f"无法加载PAVAREAl.photo: {e}")
        
        # 显示首页内容
        self.show_home()
    
    def create_navigation(self):
        """创建导航栏"""
        nav_frame = ttk.Frame(self.main_frame)
        nav_frame.pack(fill=tk.X)
        
        # 创建导航按钮
        home_btn = ttk.Button(nav_frame, text="首页", command=self.show_home, style="Primary.TButton")
        home_btn.pack(side=tk.LEFT, padx=5, pady=5)
        
        features_btn = ttk.Button(nav_frame, text="产品特点", command=self.show_features, style="Secondary.TButton")
        features_btn.pack(side=tk.LEFT, padx=5, pady=5)
        
        specs_btn = ttk.Button(nav_frame, text="技术规格", command=self.show_specifications, style="Secondary.TButton")
        specs_btn.pack(side=tk.LEFT, padx=5, pady=5)
        
        gallery_btn = ttk.Button(nav_frame, text="产品图库", command=self.show_gallery, style="Secondary.TButton")
        gallery_btn.pack(side=tk.LEFT, padx=5, pady=5)
        
        # 添加图片上传按钮
        upload_btn = ttk.Button(nav_frame, text="上传图片", command=self.upload_image, style="Secondary.TButton")
        upload_btn.pack(side=tk.RIGHT, padx=5, pady=5)
    
    def clear_content(self):
        """清空内容区域"""
        for widget in self.content_frame.winfo_children():
            widget.destroy()
    
    def show_home(self):
        """显示首页内容"""
        self.clear_content()
        
        # 产品标题
        title_label = ttk.Label(self.content_frame, text=self.product_data["name"], style="Header.TLabel")
        title_label.pack(pady=20)
        
        # 产品图片
        image_frame = ttk.Frame(self.content_frame)
        image_frame.pack(pady=20)
        
        if self.product_data["image_path"]:
            try:
                # 最安全的图片加载方式
                with Image.open(self.product_data["image_path"]) as img:
                    # 转换为RGB模式，避免透明度问题
                    if img.mode not in ('RGB', 'L'):
                        img = img.convert('RGB')
                    img.thumbnail((400, 300), Image.Resampling.LANCZOS)
                    photo = ImageTk.PhotoImage(img)
                
                image_label = ttk.Label(image_frame, image=photo)
                image_label.image = photo  # 保持引用，防止被垃圾回收
                image_label.pack()
            except Exception as e:
                print(f"首页图片加载错误: {e}")
                error_label = ttk.Label(image_frame, text="无法加载图片", style="Content.TLabel")
                error_label.pack()
        else:
            no_image_label = ttk.Label(image_frame, text="暂无产品图片", style="Content.TLabel")
            no_image_label.pack()
        
        # 产品描述
        desc_label = ttk.Label(self.content_frame, text=self.product_data["description"], style="Content.TLabel", wraplength=800, justify=tk.CENTER)
        desc_label.pack(pady=20)
        
        # 行动按钮
        action_frame = ttk.Frame(self.content_frame)
        action_frame.pack(pady=30)
        
        learn_more_btn = ttk.Button(action_frame, text="了解更多", command=self.show_features, style="Primary.TButton")
        learn_more_btn.pack(side=tk.LEFT, padx=10)
        
        specs_btn = ttk.Button(action_frame, text="查看规格", command=self.show_specifications, style="Secondary.TButton")
        specs_btn.pack(side=tk.LEFT, padx=10)
    
    def show_features(self):
        """显示产品特点"""
        self.clear_content()
        
        # 标题
        title_label = ttk.Label(self.content_frame, text="产品特点", style="Subheader.TLabel")
        title_label.pack(pady=20)
        
        # 特点列表
        features_frame = ttk.Frame(self.content_frame)
        features_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        for i, feature in enumerate(self.product_data["features"]):
            feature_frame = ttk.Frame(features_frame)
            feature_frame.pack(fill=tk.X, pady=10)
            
            # 序号标签
            number_label = ttk.Label(feature_frame, text=f"{i+1}.", font=("Arial", 14, "bold"), foreground=self.colors["accent"])
            number_label.pack(side=tk.LEFT, padx=10)
            
            # 特点文本
            feature_label = ttk.Label(feature_frame, text=feature, style="Content.TLabel", wraplength=700, justify=tk.LEFT)
            feature_label.pack(side=tk.LEFT, padx=10)
        
        # 返回按钮
        back_btn = ttk.Button(self.content_frame, text="返回首页", command=self.show_home, style="Secondary.TButton")
        back_btn.pack(pady=30)
    
    def show_specifications(self):
        """显示技术规格"""
        self.clear_content()
        
        # 标题
        title_label = ttk.Label(self.content_frame, text="技术规格", style="Subheader.TLabel")
        title_label.pack(pady=20)
        
        # 规格表格
        specs_frame = ttk.Frame(self.content_frame)
        specs_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        for i, (key, value) in enumerate(self.product_data["specifications"].items()):
            # 创建行框架
            row_frame = ttk.Frame(specs_frame)
            row_frame.pack(fill=tk.X, pady=8)
            
            # 设置交替背景色
            if i % 2 == 0:
                row_frame.configure(style="TFrame")
            else:
                # 创建一个自定义样式用于交替行
                self.style.configure("Alternate.TFrame", background="#e9ecef")
                row_frame.configure(style="Alternate.TFrame")
            
            # 规格名称
            spec_name_label = ttk.Label(row_frame, text=key, font=("Arial", 12, "bold"), width=15, anchor=tk.W)
            spec_name_label.pack(side=tk.LEFT, padx=20, pady=5)
            
            # 规格值
            spec_value_label = ttk.Label(row_frame, text=value, style="Content.TLabel", anchor=tk.W)
            spec_value_label.pack(side=tk.LEFT, padx=20, pady=5, fill=tk.X)
        
        # 返回按钮
        back_btn = ttk.Button(self.content_frame, text="返回首页", command=self.show_home, style="Secondary.TButton")
        back_btn.pack(pady=30)
    
    def show_gallery(self):
        """显示产品图库"""
        self.clear_content()
        
        # 标题
        title_label = ttk.Label(self.content_frame, text="产品图库", style="Subheader.TLabel")
        title_label.pack(pady=20)
        
        # 图片展示
        if self.product_data["image_path"]:
            try:
                # 最安全的图片加载方式
                with Image.open(self.product_data["image_path"]) as img:
                    # 转换为RGB模式，避免透明度问题
                    if img.mode not in ('RGB', 'L'):
                        img = img.convert('RGB')
                    img.thumbnail((600, 400), Image.Resampling.LANCZOS)
                    photo = ImageTk.PhotoImage(img)
                
                image_label = ttk.Label(self.content_frame, image=photo)
                image_label.image = photo  # 保持引用，防止被垃圾回收
                image_label.pack(pady=20)
            except Exception as e:
                print(f"图库图片加载错误: {e}")
                error_label = ttk.Label(self.content_frame, text="无法加载图片", style="Content.TLabel")
                error_label.pack(pady=20)
        else:
            no_image_label = ttk.Label(self.content_frame, text="暂无产品图片", style="Content.TLabel")
            no_image_label.pack(pady=20)
        
        # 上传图片按钮
        upload_btn = ttk.Button(self.content_frame, text="上传图片", command=self.upload_image, style="Primary.TButton")
        upload_btn.pack(pady=20)
        
        # 返回按钮
        back_btn = ttk.Button(self.content_frame, text="返回首页", command=self.show_home, style="Secondary.TButton")
        back_btn.pack(pady=20)
    
    def upload_image(self):
        """上传产品图片 - 简化版本，避免macOS兼容性问题"""
        try:
            # 先保存当前图片路径作为备份
            backup_image = self.product_data["image_path"]
            
            # 使用更简单的文件对话框，避免复杂的文件类型过滤
            file_path = filedialog.askopenfilename()
            
            if file_path:
                print(f"选择的文件路径: {file_path}")
                
                # 只检查文件扩展名，不进行复杂的图片验证
                ext = os.path.splitext(file_path)[1].lower()
                if ext in ['.png', '.jpg', '.jpeg', '.gif', '.bmp', '.tiff', '.webp']:
                    try:
                        # 尝试加载图片，但不进行复杂操作
                        img = Image.open(file_path)
                        img.thumbnail((100, 100))  # 只进行简单缩放测试
                        img.close()
                        
                        self.product_data["image_path"] = file_path
                        print("图片加载成功")
                        messagebox.showinfo("成功", "图片上传成功！")
                        
                        # 使用最安全的方式刷新页面
                        self.refresh_current_page()
                    except Exception as e:
                        print(f"图片处理错误: {e}")
                        self.product_data["image_path"] = backup_image
                        messagebox.showerror("错误", "图片处理失败，请选择其他图片")
                else:
                    messagebox.showinfo("提示", "请选择有效的图片文件")
            else:
                print("用户取消了文件选择")
        except Exception as e:
            print(f"上传功能错误: {e}")
            # 不使用messagebox，避免可能的tkinter问题
            # 直接在控制台显示错误信息
            print("上传图片时发生错误，请检查控制台输出")

    def refresh_current_page(self):
        """刷新当前页面"""
        current_widgets = self.content_frame.winfo_children()
        if current_widgets:
            first_widget = current_widgets[0]
            widget_text = first_widget.cget("text")
            if "产品图库" in widget_text:
                self.show_gallery()
            elif "产品特点" in widget_text:
                self.show_features()
            elif "技术规格" in widget_text:
                self.show_specifications()
            else:
                self.show_home()

if __name__ == "__main__":
    # 检查并安装必要的库
    try:
        import tkinter as tk
        from tkinter import ttk, messagebox, filedialog
        from PIL import Image, ImageTk
    except ImportError:
        import subprocess
        import sys
        subprocess.check_call([sys.executable, "-m", "pip", "install", "Pillow"])
        
        import tkinter as tk
        from tkinter import ttk, messagebox, filedialog
        from PIL import Image, ImageTk
    
    root = tk.Tk()
    app = ProductIntroductionApp(root)
    root.mainloop()