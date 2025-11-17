import cv2
import os


def convert_jpg_to_png_in_folder(folder_path, output_folder_path):
    # 确保输出文件夹存在，如果不存在则创建
    if not os.path.exists(output_folder_path):
        os.makedirs(output_folder_path)

    # 遍历文件夹中的所有文件
    for filename in os.listdir(folder_path):
        if filename.lower().endswith(".jpg") or filename.lower().endswith(".jpeg"):
            # 构造完整的文件路径
            jpg_image_path = os.path.join(folder_path, filename)
            # PNG文件名（保持原文件名，但扩展名改为.png）
            png_filename = os.path.splitext(filename)[0] + '.png'
            png_image_path = os.path.join(output_folder_path, png_filename)

            # 读取JPG图片
            image = cv2.imread(jpg_image_path)

            # 检查图片是否成功读取
            if image is None:
                print(f"无法读取图片：{jpg_image_path}")
                continue

            # 将图片保存为PNG格式
            cv2.imwrite(png_image_path, image)
            print(f"图片已转换为PNG格式并保存到：{png_image_path}")


# 使用示例
if __name__ == "__main__":
    # JPG图片所在的文件夹路径
    input_folder_path = 'D:\\xmsp\\input'  # 替换为你的JPG图片文件夹路径
    # PNG图片保存的文件夹路径
    output_folder_path ='D:\\xmsp\\out'  # 替换为你想要保存PNG图片的文件夹路径

    convert_jpg_to_png_in_folder(input_folder_path, output_folder_path)