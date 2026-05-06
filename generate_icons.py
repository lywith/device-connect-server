"""
生成应用图标
使用 Pillow 库创建简单的图标
"""
from PIL import Image, ImageDraw, ImageFont
import os

def create_icon(size, filename):
    """创建指定尺寸的图标"""
    # 创建图像
    img = Image.new('RGB', (size, size), color='#667eea')
    draw = ImageDraw.Draw(img)
    
    # 绘制圆形背景
    margin = size // 10
    draw.ellipse([margin, margin, size-margin, size-margin], fill='#764ba2')
    
    # 绘制文字 "DC"
    try:
        # 尝试使用系统字体
        font_size = size // 3
        font = ImageFont.truetype("arial.ttf", font_size)
    except:
        # 如果找不到字体，使用默认字体
        font = ImageFont.load_default()
    
    # 计算文字位置（居中）
    text = "DC"
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    x = (size - text_width) // 2
    y = (size - text_height) // 2
    
    # 绘制文字
    draw.text((x, y), text, fill='white', font=font)
    
    # 保存图标
    img.save(filename)
    print(f" 已创建图标: {filename} ({size}x{size})")

if __name__ == '__main__':
    print("生成应用图标...")
    
    # 确保在 templates 目录
    templates_dir = os.path.join(os.path.dirname(__file__), 'templates')
    
    # 创建不同尺寸的图标
    create_icon(192, os.path.join(templates_dir, 'icon-192.png'))
    create_icon(512, os.path.join(templates_dir, 'icon-512.png'))
    
    print(" 图标生成完成!")
