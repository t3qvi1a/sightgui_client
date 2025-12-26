import pyautogui
import utils
import ollama
import json
import time
from jinja2 import Template

def get_screenshot(image_path, loop_rounds=0):
    """get a screenshot"""
    time.sleep(2)
    screenshot = pyautogui.screenshot()
    screenshot.save(image_path + "screenshot_" + str(loop_rounds) + ".png") 

def process_result(result, loop_rounds=0):
    """process and trim results"""
    # store image
    image_path = "./images/"
    results_path = "./results/"
    try:
        result['labeled_image'].save(image_path + "labeled_image_" + str(loop_rounds) + ".png")
    except Exception as e:
        print(f"error: {e}")
    
    # store results
    with open(results_path + "parsed_content_" + str(loop_rounds) + ".txt", "w", encoding = "utf-8") as f:
        f.write(result["parsed_content"])
    # with open(results_path + "label_coordinates_" + str(loop_rounds) + ".txt", "w", encoding = "utf-8") as f:
    #     f.write(str(result["label_coordinates"]))

    # trim results 
    # 仅保留识别结果的 content 字段
<<<<<<< HEAD
    input_path = results_path + "parsed_content_" + str(loop_rounds) + ".txt"
    output_path = results_path + "parsed_content_trimmed_" + str(loop_rounds) + ".txt"
=======
    input_path = result_path + "parsed_content_" + str(loop_rounds) + ".txt"
    output_path = result_path + "parsed_content_trimmed_" + str(loop_rounds) + ".txt"
>>>>>>> 15b5656a971f1a9b5cae4adfb648092a5b0da8c5
    utils.simplify_icon_txt(input_path, output_path)

if __name__ == "__main__":

    image_path = "./images/"
    result_path = "./results/"
    user_target = input("请输入指令: ")
    # user_target = "打开谷歌浏览器，搜索计算机视觉"
    # user_target = "打开谷歌浏览器，打开github，点击搜索框，搜索sightgui"

    # get prompt
    prompt_path = "./prompt/prompt_loop_en.txt"
    with open(prompt_path, "r", encoding="utf-8") as f:
        content = Template(f.read())

    # instuction lists
    instructions = []

    # begin loops
    loop_rounds = 1
    MAX_LOOPS = 5
    while loop_rounds <= MAX_LOOPS:
        get_screenshot(image_path, loop_rounds)
        trimmed_result_path = result_path + "parsed_content_trimmed_" + str(loop_rounds) + ".txt"

        result = utils.process_image(
            image_path = image_path + "screenshot_" + str(loop_rounds) + ".png",
            box_threshold = 0.95,
            iou_threshold = 0.05,
            use_paddleocr = False,
            imgsz = 640
        )

        if result['status'] == 'success':
            process_result(result, loop_rounds)
        with open(trimmed_result_path, "r", encoding="utf-8") as f:
            trimmed_results = f.read()
        
<<<<<<< HEAD
        formatted_instructions = '\n'.join([f"{i+1}. {item}" for i, item in enumerate(instructions)])
=======
        formatted_instrucitions = '\n'.join([f"{i+1}. {item}" for i, item in enumerate(instructions)])
>>>>>>> 15b5656a971f1a9b5cae4adfb648092a5b0da8c5
        prompt = content.render(
            user_target = user_target, 
            instructions = formatted_instructions,
            trimmed_results = trimmed_results
        )

<<<<<<< HEAD
        # get llm reply and store output in logfile
        log_path = "./logs/"
        log_file = log_path + "log_" + str(loop_rounds) + ".txt"
        result_image = "./images/labeled_image_" + str(loop_rounds) + ".png"
        # print(f"\n ROUND {loop_rounds}: \n PROMPT: \n{prompt} \n\n")
        # reply = ollama.get_llm_reply(prompt)
        reply = ollama.get_llm_reply(prompt, result_image)
        # print(f"\n REPLY: \n{reply}\n\n")
        with open(log_file, "w", encoding="utf-8") as file:
            file.write(f"ROUND {loop_rounds}\n")
            file.write(f"PROMPT: \n {prompt}\n")
            file.write(f"REPLY: \n {reply}\n")
=======
        # get llm reply
        result_image = "./images/labeled_image_" + str(loop_rounds) + ".png"
        print(f"\n ROUND {loop_rounds}: \n PROMPT: \n{prompt} \n\n")
        # reply = ollama.get_llm_reply(prompt)
        reply = ollama.get_llm_reply(prompt, result_image)
        print(f"\n REPLY: \n{reply}\n\n")
>>>>>>> 15b5656a971f1a9b5cae4adfb648092a5b0da8c5

        instructions.append(reply)
        if reply == "{}":
            break

        # execute instructions
        commands = utils.extract_commands(reply)
        for command in commands:
            action = command["action"]
            target = command["target"]
        if action == "click" or action == "double_click":
            search_target = target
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

        # after execution
        loop_rounds += 1

    # finish loops
<<<<<<< HEAD
    formatted_instructions = '\n'.join([f"{i+1}. {item}" for i, item in enumerate(instructions)])
    print(f"\n\nFINISHED executing commands:\n{formatted_instructions}")
=======
    print(f"\n\nFINISHED executing commands:\n{instructions}")
>>>>>>> 15b5656a971f1a9b5cae4adfb648092a5b0da8c5
