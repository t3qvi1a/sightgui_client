import requests
import base64

# conversation_history = ""

def image_to_base64(image_path):
    with open(image_path, "rb") as img:
        return base64.b64encode(img.read()).decode("utf-8")

def get_llm_reply(prompt, image_path=None):
    # global conversation_history
    # full_prompt = conversation_history + f"USER: \n{prompt}\n"
    payload = {
        # --- vision model
        "model": "gemma3",
        # "model": "llava:7b",
        # "model": "qwen3-vl:8b",
        # "model": "llava-llama3:8b",

        # --- thinking model
        # "model": "deepseek-r1",

        # --- common model
        # "model": "qwen2.5:3b",
        # "model": "llama3.1:8b",
<<<<<<< HEAD
        # "model": "minicpm-v:8b", # too slow
=======
        # "model": "minicpm-v:8b",
>>>>>>> 15b5656a971f1a9b5cae4adfb648092a5b0da8c5

        "prompt": prompt,
        "stream": False
    }

    if image_path is not None:
        payload["images"] = [image_to_base64(image_path)]

    response = requests.post(
        "http://localhost:11434/api/generate",
        json = payload
    )

    reply = response.json()["response"]
    # conversation_history += f"USER: \n{prompt}\n\nREPLY: \n{reply}\n\n\n"
    return reply

if __name__ == "__main__":
<<<<<<< HEAD
    
    reply1 = get_llm_reply(
        "记住下面这句话：我的测试编号是 9527。请只回答：OK"
    )
    print("Reply 1:", reply1)

    # Step 2：不再提供任何上下文，直接提问
    reply2 = get_llm_reply(
        "我的测试编号是多少？请只回答一个数字。"
    )
    print("Reply 2:", reply2)
=======
    print()
>>>>>>> 15b5656a971f1a9b5cae4adfb648092a5b0da8c5
