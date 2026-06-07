#!/usr/bin/env python3
"""Class Activity Score - 班级活动计分工具

用法:
  python3 score.py add <成员名>             添加成员
  python3 score.py activity <成员名> <分数>  记录一次活动得分
  python3 score.py show                     显示所有成员及分数排行
  python3 score.py member <成员名>           查看单个成员分数
  python3 score.py reset                    清零所有分数
  python3 score.py demo                     运行演示

数据自动保存在 class_data.json 中。
"""

import argparse
import json
import os

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "class_data.json")


def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"members": {}}


def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def cmd_add(args):
    data = load_data()
    name = args.name
    if name in data["members"]:
        print(f"成员 {name} 已存在，当前分数: {data['members'][name]}")
    else:
        data["members"][name] = 0
        save_data(data)
        print(f"已添加成员: {name}")


def cmd_activity(args):
    data = load_data()
    name = args.name
    points = args.points
    if name not in data["members"]:
        print(f"成员 {name} 不存在，请先用 add 添加")
        return
    data["members"][name] += points
    save_data(data)
    if points >= 0:
        print(f"{name} +{points} 分，当前总分: {data['members'][name]}")
    else:
        print(f"{name} {points} 分，当前总分: {data['members'][name]}")


def cmd_show(args):
    data = load_data()
    members = data["members"]
    if not members:
        print("暂无成员记录。使用 add <成员名> 添加。")
        return
    ranked = sorted(members.items(), key=lambda x: x[1], reverse=True)
    print(f"{'排名':>4}  {'姓名':<8}  {'分数':>6}")
    print("-" * 24)
    for i, (name, score) in enumerate(ranked, 1):
        print(f"{i:>4}  {name:<8}  {score:>6}")


def cmd_member(args):
    data = load_data()
    name = args.name
    if name not in data["members"]:
        print(f"成员 {name} 不存在")
    else:
        print(f"{name}: {data['members'][name]} 分")


def cmd_reset(args):
    data = {"members": {}}
    save_data(data)
    print("已清零所有分数和成员记录")


def cmd_demo(args):
    data = {"members": {}}
    for m in ["张三", "李四", "王芳", "赵明"]:
        data["members"][m] = 0
    data["members"]["张三"] = 5
    data["members"]["李四"] = 3
    data["members"]["王芳"] = 4
    data["members"]["赵明"] = 2
    save_data(data)
    print("=== 班级活动分数演示 ===")
    ranked = sorted(data["members"].items(), key=lambda x: x[1], reverse=True)
    print(f"{'排名':>4}  {'姓名':<8}  {'分数':>6}")
    print("-" * 24)
    for i, (name, score) in enumerate(ranked, 1):
        print(f"{i:>4}  {name:<8}  {score:>6}")
    print()
    print("提示：用 activity <姓名> <分数> 记录新分数，用 show 查看排行")


def main():
    parser = argparse.ArgumentParser(description="班级活动计分工具")
    sub = parser.add_subparsers(dest="command")
    sub.required = True

    p_add = sub.add_parser("add", help="添加成员")
    p_add.add_argument("name", help="成员姓名")

    p_act = sub.add_parser("activity", help="记录活动得分")
    p_act.add_argument("name", help="成员姓名")
    p_act.add_argument("points", type=int, help="得分（负数表示扣分）")

    sub.add_parser("show", help="显示排行")

    p_mem = sub.add_parser("member", help="查看单个成员")
    p_mem.add_argument("name", help="成员姓名")

    sub.add_parser("reset", help="清零所有记录")
    sub.add_parser("demo", help="运行演示示例")

    args = parser.parse_args()

    commands = {
        "add": cmd_add,
        "activity": cmd_activity,
        "show": cmd_show,
        "member": cmd_member,
        "reset": cmd_reset,
        "demo": cmd_demo,
    }
    commands[args.command](args)


if __name__ == "__main__":
    main()
