import requests
from PIL import Image
import base64
import io
import pyautogui
from time import sleep
import pyperclip
import ast
import json

def process_image(
        image_path: str,
        api_url: str = "http://172.27.76.36:8000/process_image",
        box_threshold: float = 0.05,
        iou_threshold: float = 0.1,
        use_paddleocr: bool = True,
        imgsz: int = 640
):
    """ 处理图像，返回处理结果字典 """
    files = {
        'file': ('image.png', open(image_path, 'rb'), 'image/png')
    }

    params = {
        'box_threshold': box_threshold,
        'iou_threshold': iou_threshold,
        'use_paddleocr': use_paddleocr,
        'imgsz': imgsz
    }

    response = requests.post(api_url, files=files, params=params)

    if response.status_code == 200:
        result = response.json()

        if result['status'] == 'success':
            labeled_image = Image.open(io.BytesIO(base64.b64decode(result['labeled_image'])))
            return {
                'status': 'success',
                'labeled_image': labeled_image,
                'parsed_content': result['parsed_content'],
                'label_coordinates': result['label_coordinates']
            }
        else:
            return {'status': 'error', 'message': result.get('message', 'Unknown error')}
    else:
        return {'status': 'error', 'message': f'HTTP error {response.status_code}'}

def parse_icon_data(content_str):
    """ 将返回的 parsed_content 逐行解析成一个字典 """
    icons = []
    lines = content_str.strip().split('\n')
    for line in lines:
        if line.startswith('icon '):
            try:
                # 提取花括号中的内容
                dict_str = line[line.index('{'):line.rindex('}') + 1]
                # 解析字符串为字典
                icon_data = ast.literal_eval(dict_str)
                icons.append(icon_data)
            except Exception as e:
                print(f"error: {e}")
                continue
    return icons

def bbox_to_coords(bbox, screen_width, screen_height):
    """ 将归一化 bbox 转换为 Windows 屏幕坐标 """
    xmin, ymin, xmax, ymax = bbox

    # bbox 是 0-1 范围的比例坐标，直接按比例映射即可
    x_center = int((xmin + xmax) / 2 * screen_width)
    y_center = int((ymin + ymax) / 2 * screen_height)

    print("\n坐标转换详情:")
    print(f"屏幕尺寸: {screen_width} x {screen_height}")
    print(f"原始bbox: {bbox}")
    print(f"x中心比例: {(xmin + xmax)/2:.4f}, 像素: {x_center}")
    print(f"y中心比例: {(ymin + ymax)/2:.4f}, 像素: {y_center}")

    # 限制在屏幕范围内
    x_center = max(0, min(x_center, screen_width))
    y_center = max(0, min(y_center, screen_height))

    return x_center, y_center

def find_coordinates(icons, searched_content):
    """ 在 icons 列表中搜索指定内容 """
    print(f"正在搜索: {searched_content}")
    for i, icon in enumerate(icons):
        if isinstance(icon, dict) and 'content' in icon:
            content = icon['content'].strip()
            if searched_content.lower() in content.lower():
                print(f"找到图标索引: {i}")
                return icon['bbox']
    return None

def get_screenshot(image_path):
    """ 截图 """
    time.sleep(3)
    screenshot = pyautogui.screenshot()
    screenshot.save(image_path + "screenshot.png")

def extract_commands(content):
    """ 从字符串中读取指令 """
    commands = []
    for line in content.strip().split("\n"):
        line = line.strip()
        if line:
            commands.append(json.loads(line))
    return commands

def click_bbox(bbox):
    """ 单击指定 bbox """
    screen_width, screen_height = pyautogui.size()
    x, y = bbox_to_coords(bbox, screen_width, screen_height)
    pyautogui.moveTo(x, y, duration=0.5)
    sleep(1)
    pyautogui.click()
    print(f"已单击坐标: x={x}, y={y}")

def double_click_bbox(bbox):
    """ 双击指定 bbox """
    screen_width, screen_height = pyautogui.size()
    x, y = bbox_to_coords(bbox, screen_width, screen_height)
    pyautogui.moveTo(x, y, duration=0.5)
    sleep(1)
    pyautogui.doubleClick()
    print(f"已双击坐标: x={x}, y={y}")

def contains_chinese(text: str) -> bool:
    """ 判断字符串中是否含有中文 """
    for ch in text:
        if '\u4e00' <= ch <= '\u9fff':
            return True
    return False

def type_content(content):
    """ 输入 content """
    if contains_chinese(content):
        pyperclip.copy(content)
        pyautogui.hotkey("ctrl", "v")
    else:
        pyautogui.write(content, interval=0.1)

def simplify_icon_txt(input_path, output_path):
    """
    读取 txt 文件，将每一行 icon 信息中只保留 content 字段
    """
    with open(input_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    new_lines = []

    for line in lines:
        line = line.strip()
        if not line:
            continue

        try:
            # 拆分 "icon 0:" 和 dict 部分
            prefix, dict_str = line.split(":", 1)

            # 安全解析为 Python dict
            data = ast.literal_eval(dict_str.strip())

            # 只保留 content
            content = data.get("content", "")

            # 重新构造行
            new_line = f"{prefix}: {{'content': '{content}'}}"
            new_lines.append(new_line)

        except Exception as e:
            # 如果解析失败，原样保留（防止数据丢失）
            print(f"解析失败，跳过该行: {line}")
            new_lines.append(line)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(new_lines))

if __name__ == "__main__":
    screen_width, screen_height = pyautogui.size()
    print(screen_width)
    print(screen_height)

    simplify_icon_txt(
        input_path="test/result.txt",
        output_path="test/result_modified.txt"
    )
