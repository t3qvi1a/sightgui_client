import pyautogui
import utils
import ollama
import json
import time

def get_screenshot(image_path):
    time.sleep(3)
    screenshot = pyautogui.screenshot()
    screenshot.save(image_path + "screenshot.png")

def process_result(result):
    image_path = "./images/"
    results_path = "./results/"
    try:
        result['labeled_image'].save(image_path + "labeled_image.png")
    except Exception as e:
        print(f"error: {e}")
    
    with open(results_path + "parsed_content.txt", "w", encoding = "utf-8") as f:
        f.write(result["parsed_content"])

    with open(results_path + "label_coordinates.txt", "w", encoding = "utf-8") as f:
        f.write(str(result["label_coordinates"]))


if __name__ == "__main__":

    # get commands
    prompt_path = "prompt/prompt.txt"
    with open(prompt_path, "r", encoding="utf-8") as f:
        content = f.read()
    user_instruction = input("请您输入指令：")
    prompt = content + user_instruction

    reply = ollama.get_llm_reply(prompt)
    print(f"execute following commands:\n {reply}")
    commands = utils.extract_commands(reply)
    # print(f"commands are: {commands}\n")

    # execute commands
    for command in commands:
        print(f"\nExecute command: {command}")
        action = command["action"]
        target = command["target"]
        # print(f"Action: {action}")
        # print(f"Target: {target}")

        if action == "click" or action == "double_click":
            search_target = target
            image_path = "./images/"
            get_screenshot(image_path)

            result = utils.process_image(
                image_path = image_path + "screenshot.png",
                box_threshold = 0.05,
                iou_threshold = 0.1,
                use_paddleocr = False,
                imgsz = 640
            )
            
            if result['status'] == 'success':
                process_result(result)

            icons = utils.parse_icon_data(result["parsed_content"])
            target_bbox = utils.find_coordinates(icons, search_target)
            if target_bbox:
                if action == "double_click":
                    utils.double_click_bbox(target_bbox)
                elif action == "click":
                    utils.click_bbox(target_bbox)
            else:
                print("没有找到" + search_target)

        elif action == "type":
            utils.type_content(target)
            pyautogui.press("enter")
