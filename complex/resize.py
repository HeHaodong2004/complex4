import os
from PIL import Image

def resize_images(input_folder, size=(500, 500), output_folder=None):
    if output_folder is None:
        output_folder = input_folder  # 默认覆盖保存
    else:
        os.makedirs(output_folder, exist_ok=True)

    for filename in os.listdir(input_folder):
        if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.tiff')):
            filepath = os.path.join(input_folder, filename)
            try:
                with Image.open(filepath) as img:
                    img_resized = img.resize(size, Image.LANCZOS)  # 高质量缩放
                    save_path = os.path.join(output_folder, filename)
                    img_resized.save(save_path)
                    print(f"Resized: {filename}")
            except Exception as e:
                print(f"Error resizing {filename}: {e}")

if __name__ == "__main__":
    folder = os.path.dirname(os.path.abspath(__file__))  # 当前脚本所在文件夹
    resize_images(folder, size=(500, 500))
