import os
import shutil
import sys

# 获取当前脚本所在目录
script_dir = os.path.dirname(os.path.abspath(__file__))

# 设置源目录和目标目录（使用相对路径）
source_base_dir = os.path.join(script_dir, 'assets', 'songs')
dest_dir = os.path.join(script_dir, 'img')

# 确保目标目录存在
os.makedirs(dest_dir, exist_ok=True)

def process_folder(folder_path, folder_name):
    """处理单个文件夹，查找并复制图片"""
    # 优先查找1080_base.jpg
    img1080_path = os.path.join(folder_path, '1080_base.jpg')
    base_path = os.path.join(folder_path, 'base.jpg')
    
    # 确定要复制的图片路径
    if os.path.exists(img1080_path):
        source_img_path = img1080_path
        print(f"找到1080_base.jpg文件: {img1080_path}")
    elif os.path.exists(base_path):
        source_img_path = base_path
        print(f"找到base.jpg文件: {base_path}")
    else:
        print(f"警告: 在文件夹 {folder_name} 中未找到1080_base.jpg或base.jpg文件")
        return False
    
    # 处理文件名，去掉dl_前缀
    if folder_name.startswith('dl_'):
        dest_filename = folder_name[3:] + '.jpg'
    else:
        dest_filename = folder_name + '.jpg'
    
    # 目标文件路径
    dest_img_path = os.path.join(dest_dir, dest_filename)
    
    # 复制文件
    try:
        shutil.copy2(source_img_path, dest_img_path)
        print(f"已复制: {source_img_path} -> {dest_img_path}")
        return True
    except Exception as e:
        print(f"复制文件时出错: {str(e)}")
        return False

def main():
    """主函数，遍历所有文件夹"""
    print(f"开始处理源目录: {source_base_dir}")
    print(f"目标目录: {dest_dir}")
    
    # 获取所有子文件夹
    folders = [f for f in os.listdir(source_base_dir) 
               if os.path.isdir(os.path.join(source_base_dir, f))]
    
    print(f"找到 {len(folders)} 个文件夹")
    
    # 处理每个文件夹
    processed_count = 0
    for folder_name in folders:
        folder_path = os.path.join(source_base_dir, folder_name)
        if process_folder(folder_path, folder_name):
            processed_count += 1
    
    print(f"处理完成! 成功复制 {processed_count} 个图片文件")

if __name__ == "__main__":
    main()
