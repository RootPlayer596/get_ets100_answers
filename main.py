import subprocess
import shlex
import json
from pathlib import Path
from Setting import setting
import sys 

def replace_br_in_obj(obj, old='</br>', new='\n'):
    """
    递归遍历字典/列表/字符串，将所有字符串中的 old 替换为 new。
    返回替换后的全新对象（不修改原对象）。
    """
    if isinstance(obj, str):
        return obj.replace(old, new)
    elif isinstance(obj, dict):
        return {k: replace_br_in_obj(v, old, new) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [replace_br_in_obj(item, old, new) for item in obj]
    else:
        # 数字、布尔值、None 等原样返回
        return obj
def commands(command,think=False):
    """
    通过 Shizuku/Rish 执行 Android 系统命令。
    这个函数使用 subprocess 来确保安全性和稳定性。
    """
    # 关键在这里：使用 'sh' 来调用 rish 脚本，'-c' 参数后跟我们要执行的命令
    full_command = f"sh /data/data/com.termux/files/home/rish -c '{command}'"
    
    # 使用 shlex.split() 来安全地分割命令，避免 shell 注入风险
    args = shlex.split(full_command)
    
    try:
        # 执行命令
        # capture_output=True 会捕获标准输出和标准错误
        # text=True 确保输出是字符串，而不是字节流
        result = subprocess.run(args, capture_output=True, text=True, check=True)
        if think: 
            print(f"T：\n{result.stdout}")
        return result.stdout
    except subprocess.CalledProcessError as e:
        if think:
            print(f"Error ：\n{e.stderr}")
        return None
    except FileNotFoundError:
        print(" 错误：未找到 'sh' 或 'rish' 脚本。请确保它们在 PATH 中，或使用绝对路径。")
        return None
file_math = 0
init_file = []
null_answer = 0
command = 0
answer_file = []
answer = []
answers = ""
json_answer = ""
path = ""
answer_get = 0
shell_activity = 0
user_answer = ""
def get_answer_file_and_copy():
    global file_math, init_file,null_answer,command,answer_get
    init_file = []
    thinking = 0
    thinks = 0
    while True: 
        try:
            init_file = list(commands("cd /storage/emulated/0/Android/data/com.ets100.secondary/files/Download/ETS_secondary/resource/ && find -name 'content2.json'",0).split())
        except Exception as n: 
            pass
        else: 
            if init_file == []: 
                try :
                    thinking = int(len(list(commands("ls /storage/emulated/0/Android/data/com.ets100.secondary/files/Download/ETS_secondary/resource/"))) - 1)
                except Exception as e :
                    thinks = 10
                if thinking :
                    print("获取失败,正在重试")
                    thinks += 1
                    if thinks == 10: 
                        print("你的文件似乎损坏了")
                        thinking = 0
                if thinking == 0 :
                    if thinks < 10 :
                        print("你似乎没下载任意一套试卷")
                    answer_get ="bad"
                    return answer_file,answer_get
                pass
            else:
                break
    file_math = 0
    while len(init_file) != (file_math + 0) : 
        init_file[file_math] = init_file[file_math].removeprefix("./")
        print(f"获取{file_math +1}中...")
        command = f"cp /storage/emulated/0/Android/data/com.ets100.secondary/files/Download/ETS_secondary/resource/{init_file[file_math]} /storage/emulated/0/iiiii....nn/get_ets100_answer/answers && mv /storage/emulated/0/iiiii....nn/get_ets100_answer/answers/content2.json /storage/emulated/0/iiiii....nn/get_ets100_answer/answers/answer{file_math + 1}.json"
        null_answer = commands(command,0)
        print(f"获取{file_math +1}中...")
        answer_file.append(f"/storage/emulated/0/iiiii....nn/get_ets100_answer/answers/answer{file_math + 1}.json")
        file_math += 1
    file_math = 0
    print("获取完毕")
    answer_get = 1
    return answer_file,answer_get

def get_answer():
    global answer_file,answer,file_math,answers
    if answer_get == "bad":
        return answer
    while len(init_file) != (file_math + 0) :
        path = Path(answer_file[file_math])
        json_answer = path.read_text()
        answers = json.loads(json_answer)
        #将</br>换为\n
        try: 
            if answers["info"]["xt_nr"]: 
                answers = replace_br_in_obj(answers)
                try:
                    answers["info"]["xt_nr"] = answers["info"]["xt_nr"].replace("</p>","")
                    answers["info"]["xt_nr"] = answers["info"]["xt_nr"].replace("<p>","")
                except Exception as e: 
                    pass
        except Exception as e: 
            pass
        answer.append(answers)
        file_math += 1
    return answer
# 标准化 setting（去除键的首尾空格）
norm_setting = {k.strip(): v for k, v in setting.items()}

def infer_class(group):
    """根据题目特征自动判断属于哪个 class"""
    struct_type = group["structure_type"]
    info = group["info"]

    if struct_type == "collector.fill":
        return "class four"

    xtlist = info.get("xtlist", [])
    has_global_text = bool(info.get("st_nr", "").strip() or info.get("value", "").strip())
    if has_global_text:
        return "class three"

    has_image_option = False
    for q in xtlist:
        for opt in q.get("xxlist", []):
            if opt.get("xx_wj", "").strip().endswith(".jpg"):
                has_image_option = True
                break
        if has_image_option:
            break

    return "class two" if has_image_option else "class one"


import re

def parse_question_filter(question_input):
    if question_input == "all" or question_input is None:
        return None
    if isinstance(question_input, int):
        return {question_input}
    if isinstance(question_input, list):
        return set(question_input)
    if isinstance(question_input, str):
        result = set()
        parts = question_input.replace(' ', '').split(',')
        for part in parts:
            if '-' in part:
                start, end = map(int, part.split('-'))
                result.update(range(start, end + 1))
            else:
                result.add(int(part))
        return result
    raise ValueError("不支持的过滤类型")

def print_answers_by_content(data_list, questions="all", class_type=None):
    # 解析用户选择的过滤集合
    filter_set = parse_question_filter(questions)

    # 【修改】统计所有题目的总数（不依赖 filter_set）
    total_all = 0
    for group in data_list:
        struct_type = group["structure_type"]
        info = group["info"]
        if struct_type == "collector.choose":
            total_all += len(info.get("xtlist", []))
        elif struct_type == "collector.fill":
            total_all += len(info.get("std", []))
    print(f"共 {total_all} 题\n")

    # 以下为原来的打印逻辑（只打印 filter_set 中指定的题目）
    norm_setting = {k.strip(): v for k, v in setting.items()}
    field_order = ["message", "number", "question", "answer_coming", "options", "answer"]

    def infer_class(group):
        if group["structure_type"] == "collector.fill":
            return "class four"
        info = group["info"]
        has_global_text = bool(info.get("st_nr", "").strip() or info.get("value", "").strip())
        if has_global_text:
            return "class three"
        xtlist = info.get("xtlist", [])
        for q in xtlist:
            for opt in q.get("xxlist", []):
                if opt.get("xx_wj", "").strip().endswith(".jpg"):
                    return "class two"
        return "class one"

    for group in data_list:
        if class_type:
            config = norm_setting.get(class_type, {}).get("output", {})
        else:
            cls = infer_class(group)
            config = norm_setting.get(cls, {}).get("output", {})

        struct_type = group["structure_type"]
        info = group["info"]
        global_text = info.get("st_nr", "").strip() or info.get("value", "").strip()

        if struct_type == "collector.choose":
            xtlist = info["xtlist"]
            for q in xtlist:
                raw = q["xt_nr"].strip()
                match = re.search(r'^\d+', raw)
                q_num = int(match.group()) if match else None
                # 根据用户选择的过滤条件决定是否输出
                if filter_set is not None and q_num not in filter_set:
                    continue

                if '.' in raw:
                    parts = raw.split('.', 1)
                    number = parts[0] + '.'
                    question_text = parts[1].strip() if len(parts) > 1 else ""
                else:
                    number = raw
                    question_text = ""
                if not question_text:
                    question_text = q.get("xt_value", "").strip()

                options = []
                for opt in q["xxlist"]:
                    letter = opt["xx_mc"]
                    text = opt["xx_nr"].strip()
                    if not text and opt["xx_wj"]:
                        text = f"[图片: {opt['xx_wj']}]"
                    options.append(f"{letter}. {text}")
                options_str = " | ".join(options)

                answer = q["answer"]

                for field in field_order:
                    if config.get(field) != "true":
                        continue
                    if field == "message":
                        print(f"message: {global_text}" if global_text else "message: ")
                    elif field == "number":
                        print(f"number: {number}")
                    elif field == "question":
                        print(f"question: {question_text}")
                    elif field == "answer_coming":
                        print(f"answer_coming: (choose)")
                    elif field == "options":
                        print(f"options: {options_str}")
                    elif field == "answer":
                        print(f"answer: {answer}")
                print()

        elif struct_type == "collector.fill":
            std_list = info.get("std", [])
            for item in std_list:
                q_num = int(item['th'])
                if filter_set is not None and q_num not in filter_set:
                    continue
                number = f"{item['th']}."
                answer = item["value"].split('/')[0]

                for field in field_order:
                    if config.get(field) != "true":
                        continue
                    if field == "message":
                        print(f"message: {global_text}" if global_text else "message: ")
                    elif field == "number":
                        print(f"number: {number}")
                    elif field == "question":
                        print(f"question: ")
                    elif field == "answer_coming":
                        print(f"answer_coming: (fill)")
                    elif field == "options":
                        print(f"options: ")
                    elif field == "answer":
                        print(f"answer: {answer}")
                print()



def remove_answer(a=1):
    """
    Warning : It might break system. Attention it by writing
    """
    global null_answer
    commands("rm -rf /storage/emulated/0/iiiii....nn/get_ets100_answer/answers/*.json")
    answer_get = 0
    if a:
        print("已移除本地答案")
    return answer_get
def remove_old_test():
    global init_file,file_math
    file_math = 0
    while len(init_file) != file_math: 
        init_file[file_math] = init_file[file_math].removesuffix("/content2.json")
        file_math += 1
    print(init_file)
    for aa in init_file:
        command = f"/storage/emulated/0/Android/data/com.ets100.secondary/files/Download/ETS_secondary/resource/{aa}"
        print(command)
        commands(f"rm -rf '{command}'/* ")
        commands(f"rmdir -f '{command}' ")
user_choose = 0
def set_opt(field, value):
    for cls in setting:
        if field in setting[cls]["output"]:
            setting[cls]["output"][field] = value
def show_fields():
    """
    展示当前 setting 中所有可修改的字段及当前值。
    若同一字段在不同 class 中的值不同，则显示值“不一致”。
    """
    # 收集所有字段及对应的值列表
    field_values = {}
    for cls, cfg in setting.items():
        output = cfg.get("output", {})
        for field, value in output.items():
            if field not in field_values:
                field_values[field] = set()
            field_values[field].add(value)
    
    # 输出结果
    for field, values in field_values.items():
        if len(values) == 1:
            value = values.pop()
            print(f"{field}: {value}")
        else:
            print(f"{field}: 不一致 (取值为 {values})")
def Easy_Ui():
    """
    The application made by Root
    """
    global answer,answer_get,user_answer,user_choose,shell_activity
    print("="*72)
    print("\t\t\tE听说答案获取脚本")
    print("="*72)
    print("警告：仅用于学习用途，24小时后请删除\n\n\n\n\n")
    while True: 
        try: 
            null_answer = commands("ls /data/local/tmp/")
            if null_answer: 
                shell_activity = 1
        except Exception as e: 
            shell_activity = 0
        if answer: 
            answer_get =1
        else: 
            answer_get = 0
        print("shell权：")
        aaa = commands("whoami").lower()
        if aaa == "shell" : 
            print("\t\033[92m已获取")
        else: 
            print("\t\033[91m未获取")
        print("\033[97m答案：")
        if answer : 
            print("\t\033[92m已获取")
        else: 
            print("\t\033[91m未获取")
        user_answer = input("\033[97m执行：\n\t1:获取答案\n\t2:删除本地答案\n\t3:显示答案\n\t4:设置\n\t5:信息\n\t6:退出\n")
        if user_answer == "1":
            answer_file,answer_get = get_answer_file_and_copy()
            answer_get = 0
            answer = get_answer()
        elif user_answer == "2":
            user_answer = input("\n1:移除本区域答案\n2:移除旧试卷(需您重新下载)")
            if user_answer == "1" :
                answer_get = remove_answer()
                answer = []
            elif user_answer == "2" :
                remove_old_test()
                answer_get = remove_answer()
                answer = []
        elif user_answer == "3":
            user_answer = input("查询类型\n1:单题\n2:多道连续题\n3:all")
            if user_answer == "1": 
                try: 
                   print_answers_by_content(answer, questions=input("题号"))
                except Exception: 
                    print("错误输入")
            elif user_answer == "2":
                try: 
                    user_choose.append(int(input("起始题目")))
                    user_choose.append(int(input("终结题目")))
                except Exception: 
                    print("错误输入")
                else: 
                    
                    try: 
                        lszj = f"{str(user_choose[0])}-{str(user_choose[1])}"
                        print_answers_by_content(answer, questions=lszh)
                    except Exception: 
                        print("错误输入")
            elif user_answer == "3":
                print_answers_by_content(answer, questions="all")
        elif user_answer == "4":
            show_fields()
            user_answer = input("更改哪一项,必须输入英文,更改为什么？通过空格区分.\n例:answer true")
            try: 
               set_opt(user_answer[0],user_answer[1])
            except Exception: 
                print("错误输入")
        elif user_answer == "5":
            print("It made by Root\n\n\n\n\n\n\n\n\n\n")
        elif user_answer == "6":
            remove_answer(a=0)
            print("See you again")
            sys.exit()
        elif user_answer == "debug": 
            eval(input())
        else: 
            print("?")
        print("\n\n\n\n\n\n\n\n\n\n")
    
    
    
Easy_Ui()
    