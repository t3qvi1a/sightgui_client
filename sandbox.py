# 示例列表
my_list = ["苹果", "香蕉", "橙子"]

# 转换列表为格式化的字符串
formatted_list = '\n'.join([f"{i+1}. {item}" for i, item in enumerate(my_list)])

# 嵌入到输出内容中
output = f"以下是水果列表:\n{formatted_list}"

print(output)

