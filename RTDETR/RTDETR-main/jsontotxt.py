import xml.etree.ElementTree as ET
import os
import cv2

# 定义一个函数来将TXT标签转换为XML标签
def txt_to_xml(txt_file_path, xml_file_path, img_size):
    tree = ET.ElementTree(ET.Element('annotation'))
    root = tree.getroot()
    root.set('verified', 'yes')

    # 创建子元素
    folder = ET.SubElement(root, 'folder')
    folder.text = 'images'

    filename = ET.SubElement(root, 'filename')
    filename.text = os.path.basename(xml_file_path).replace('.xml', '.jpg')

    # 读取TXT文件并解析内容
    with open(txt_file_path, 'r') as txt_file:
        for line in txt_file.readlines():
            parts = line.strip().split()
            class_id = int(parts[0])
            x_center, y_center, width, height = map(float, parts[1:])

            # 将归一化的坐标转换回像素坐标
            x_min = int((x_center - width / 2) * img_size[0])
            y_min = int((y_center - height / 2) * img_size[1])
            x_max = int((x_center + width / 2) * img_size[0])
            y_max = int((y_center + height / 2) * img_size[1])

            object_elem = ET.SubElement(root, 'object')
            ET.SubElement(object_elem, 'name').text = str(class_id)
            ET.SubElement(object_elem, 'pose').text = 'Unspecified'
            ET.SubElement(object_elem, 'truncated').text = '0'
            ET.SubElement(object_elem, 'difficult').text = '0'
            bndbox = ET.SubElement(object_elem, 'bndbox')
            ET.SubElement(bndbox, 'xmin').text = str(x_min)
            ET.SubElement(bndbox, 'ymin').text = str(y_min)
            ET.SubElement(bndbox, 'xmax').text = str(x_max)
            ET.SubElement(bndbox, 'ymax').text = str(y_max)

    # 保存XML文件
    tree.write(xml_file_path)

# 主程序
if __name__ == "__main__":
    txtpath = r'D:\rtdetr4\RTDETR-20241020\RTDETR-main\dataset\VOCdevkit\txt'  # TXT文件路径
    xmlpath = r'D:\rtdetr4\RTDETR-20241020\RTDETR-main\dataset\VOCdevkit\xml'  # XML文件保存路径
    imgpath = r'D:\rtdetr4\RTDETR-20241020\RTDETR-main\dataset\VOCdevkit\JPEGImages'  # 图片路径，用于获取图片尺寸

    if not os.path.exists(xmlpath):
        os.makedirs(xmlpath, exist_ok=True)

    for txt_file in os.listdir(txtpath):
        if txt_file.endswith('.txt'):
            txt_file_path = os.path.join(txtpath, txt_file)
            xml_file_path = os.path.join(xmlpath, txt_file.replace('.txt', '.xml'))

            # 获取图片尺寸
            img_name = txt_file.replace('.txt', '.jpg')
            img_path = os.path.join(imgpath, img_name)
            img = cv2.imread(img_path)
            img_size = (img.shape[1], img.shape[0])

            # 转换并保存XML文件
            txt_to_xml(txt_file_path, xml_file_path, img_size)
            print(f'Converted {txt_file} to {xml_file_path}')