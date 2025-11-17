import os
import cv2
from glob import glob

# 读取文件夹路径和保存文件夹路径
input_folder = 'D:\\xmsp\\input'  # 输入文件夹路径
output_folder = 'D:\\xmsp\\sp'  # 输出文件夹路径
video_output = os.path.join(output_folder, 'output_video.mp4')

# 确保输出文件夹存在
os.makedirs(output_folder, exist_ok=True)

# 获取所有图片文件路径
image_paths = glob(os.path.join(input_folder, '*.png'))  # 根据需要更改文件后缀

# 定义目标尺寸
target_size = (640, 480)  # (宽, 高)

# 初始化视频写入器
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
video_writer = cv2.VideoWriter(video_output, fourcc, 1 / 2, (1280, 480))  # 每张图片播放2秒

for idx, image_path in enumerate(image_paths):
    print(image_path)
    # 读取图片
    image = cv2.imread(image_path)

    # 调整图片尺寸
    resized_image = cv2.resize(image, target_size)

    # 水平拼接图片
    concatenated_image = cv2.hconcat([resized_image, resized_image])

    # 保存拼接后的图片
    output_image_path = os.path.join(output_folder, f'concatenated_{idx}.jpg')
    cv2.imwrite(output_image_path, concatenated_image)

    # 将拼接后的图片写入视频
    video_writer.write(concatenated_image)

# 释放视频写入器
video_writer.release()

print("图像处理和视频生成完成！")
