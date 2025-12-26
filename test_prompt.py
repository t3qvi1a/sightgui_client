mport ollama

if __name__ == "__main__":

    user_instruction = "打开谷歌浏览器，点击github"

    prompt_path = "prompt/prompt_loop.txt"
    with open(prompt_path, "r", encoding = "utf-8") as f:
        content = f.read()

    result_path_1 = "./results/parsed_content_modified_1.txt"
    result_path_2 = "./results/parsed_content_modified_1.txt"
    result_path_3 = "./results/parsed_content_modified_1.txt"
    with open(result_path_1, "r", encoding = "utf-8") as f:
        result_1 = f.read()
    with open(result_path_2, "r", encoding = "utf-8") as f:
        result_2 = f.read()
    with open(result_path_3, "r", encoding = "utf-8") as f:
        result_3 = f.read()

    prompt = content + user_instruction + result_1
    reply = ollama.get_llm_reply(prompt)
    print(reply)

    prompt = "请执行下一步，如果你认为已经完成任务，输出{}\n" + result_2
    reply = ollama.get_llm_reply(prompt)
    print(reply)

    prompt = "请执行下一步，如果你认为已经完成任务，输出{}\n" + result_3
    reply = ollama.get_llm_reply(prompt)
    print(reply)
