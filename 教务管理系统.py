students={}
def add_students():
    name=input("请输入学生姓名：")
    if name in students:
        print("该学生已存在")
        return
    Chinese_score = float(input("请输入语文成绩："))
    Math_score = float(input("请输入数学成绩："))
    English_score = float(input("请输入英语成绩："))
    students[name]={"语文":Chinese_score,"数学":Math_score,"英语":English_score}
    print("该学生已添加")
def update_students():
    name=input("请输入要修改的学生：")
    if name in students:
        Chinese_score = input("请输入修改的语文成绩（直接回车表示不修改）：")
        if Chinese_score:  # 非空才进
            students[name]["语文"] = float(Chinese_score)
        Math_score = input("请输入修改的数学成绩（直接回车表示不修改）：")
        if Math_score:  # 非空才进
            students[name]["数学"] = float(Math_score)
        English_score = input("请输入修改的英语成绩（直接回车表示不修改）：")
        if English_score:  # 非空才进
            students[name]["英语"] = float(English_score)
        print("修改完成")
    else:
        print("该系统无此学生")
def del_students():
    name= input("请输入要删除的学生：")
    if name in students:
        del students[name]
        print("该学生信息已被删除")
    else:
        print("该系统无此学生")
def find_students():
    name=input("请输入要查询的学生")
    if name in students:
        info=students[name]
        print(f"姓名:{name},语文:{info['语文']},数学:{info['数学']},英语:{info['英语']}")
    else:
        print("该系统无此学生")
def show_all():
    if len(students)==0:
        print("该系统无学生")
        return
    for name,info in students.items():
        print(f"姓名:{name},语文:{info['语文']},数学:{info['数学']},英语:{info['英语']}")
def count_students():
    if len(students)==0:
        print("该系统无学生")
        return
    for subject in ["语文","数学","英语"]:
        scores = [info[subject] for info in students.values()]

    # ② 三个统计值
        top = max(scores)
        low = min(scores)
        avg = sum(scores) / len(scores)

        # ③ 谁考了最高分、谁考了最低分
        top_names = []
        low_names = []
        for name, info in students.items():
            if info[subject] == top:
                top_names.append(name)
            if info[subject] == low:
                low_names.append(name)

        # ④ 输出
        print(f"{subject}：")
        print(f"    最高分 {top:.1f}  —— {'、'.join(top_names)}")
        print(f"    最低分 {low:.1f}  —— {'、'.join(low_names)}")
        print(f"    平均分 {avg:.1f}")
while True:
    print("===== 教务管理系统 =====")
    print("1.添加学生信息 ")
    print("2.修改学生信息")
    print("3.删除学生信息")
    print("4.查询学生信息")
    print("5.列出所有学生")
    print("6.统计班级成绩")
    print("7.退出系统")
    choice=input("请输入你的操作：")
    match choice:
        case "1":
            add_students()
        case "2":
            update_students()
        case "3":
            del_students()
        case "4":
            find_students()
        case "5":
            show_all()
        case "6":
            count_students()
        case "7":
            print("退出系统")
            break
        case _:
            print("输入有误，请重新输入")



