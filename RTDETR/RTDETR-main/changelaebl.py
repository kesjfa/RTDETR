import xml.etree.ElementTree as ET
import os


def rename_labels_in_xml(xml_file_path, old_label, new_label):
    # 确保文件路径是文件而不是目录
    if os.path.isdir(xml_file_path):
        print(f"Error: '{xml_file_path}' is a directory, not a file.")
        return

    # 解析XML文件
    tree = ET.parse(xml_file_path)
    root = tree.getroot()

    # 遍历XML树，查找所有的标签名称并替换
    for obj in root.findall('object'):
        # 获取当前标签名称
        current_label = obj.find('name').text

        # 如果当前标签名称与旧名称匹配，则替换为新名称
        if current_label == old_label:
            obj.find('name').text = new_label

    # 保存修改后的XML文件
    tree.write(xml_file_path)


# 使用示例
xml_file_path = 'D:\\smk\\label\\label'  # 确保这里是文件而不是目录
old_label = 'aqd_dggy'  # 替换为要更改的旧标签名称
new_label = 'aqd'  # 替换为新的标签名称

# 在尝试写入之前关闭文件
if os.path.exists(xml_file_path):
    os.close(os.open(xml_file_path, os.O_RDONLY))

rename_labels_in_xml(xml_file_path, old_label, new_label)