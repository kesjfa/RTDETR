import subprocess
import sys
import os

def convert_ui_to_py(ui_file_path, output_py_file_path):
    """
    Converts a .ui file to a .py file using pyuic5.

    :param ui_file_path: Path to the .ui file.
    :param output_py_file_path: Path to the output .py file.
    """
    # 检查.ui文件是否存在
    if not os.path.exists(ui_file_path):
        print(f"Error: The file {ui_file_path} does not exist.")
        return

    # 构建pyuic5命令
    command = [
        sys.executable, "-m", "pyuic5",
        "-o", output_py_file_path,  # 输出文件
        ui_file_path  # 输入文件
    ]

    # 执行pyuic5命令
    try:
        subprocess.check_call(command)
        print(f"Successfully converted {ui_file_path} to {output_py_file_path}")
    except subprocess.CalledProcessError as e:
        print(f"An error occurred while converting {ui_file_path} to {output_py_file_path}: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python convert_ui_to_py.py <input.ui> <output.py>")
    else:
        input_ui_file = sys.argv[1]
        output_py_file = sys.argv[2]
        convert_ui_to_py(r"D:\rtdetr4\RTDETR-20241020\RTDETR-main\main_window_1027.ui", r"D:\rtdetr4\RTDETR-20241020\RTDETR-main\hhh.py")