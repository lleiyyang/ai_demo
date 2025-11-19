#!/usr/bin/env python3
"""
刷题进度统计脚本
用法: python3 progress_tracker.py
"""

import os
import sys
from pathlib import Path
from collections import defaultdict, Counter
import argparse


def get_args():
    """获取命令行参数"""
    parser = argparse.ArgumentParser(description='统计刷题进度')
    parser.add_argument('--category', help='按分类统计')
    parser.add_argument('--difficulty', choices=['Easy', 'Medium', 'Hard'], help='按难度统计')
    parser.add_argument('--recent', type=int, help='显示最近N天完成的题目')
    return parser.parse_args()


def scan_solutions():
    """扫描所有解答文件"""
    project_root = Path(__file__).parent.parent
    solutions_dir = project_root / "solutions"

    problems = []

    # 递归扫描所有文件
    for file_path in solutions_dir.rglob("*.py"):
        if file_path.is_symlink():
            continue  # 跳过符号链接

        # 解析文件名获取题目信息
        filename = file_path.stem
        if not filename or not filename[0].isdigit():
            continue

        try:
            # 文件名格式: 001-two-sum.py
            parts = filename.split('-', 1)
            if len(parts) >= 1:
                number = int(parts[0])
                title = parts[1].replace('-', ' ').title() if len(parts) > 1 else "Unknown"

                # 获取文件路径分类
                category = file_path.parent.name

                # 从文件内容获取难度信息
                difficulty = "Unknown"
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                        if "难度: Easy" in content:
                            difficulty = "Easy"
                        elif "难度: Medium" in content:
                            difficulty = "Medium"
                        elif "难度: Hard" in content:
                            difficulty = "Hard"
                except:
                    pass

                # 获取文件修改时间
                mtime = file_path.stat().st_mtime

                problems.append({
                    'number': number,
                    'title': title,
                    'category': category,
                    'difficulty': difficulty,
                    'file_path': file_path,
                    'mtime': mtime
                })

        except (ValueError, IndexError):
            continue

    return problems


def print_statistics(problems, args):
    """打印统计信息"""
    if not problems:
        print("❌ 没有找到解答文件")
        return

    # 基础统计
    total = len(problems)
    difficulty_count = Counter(p['difficulty'] for p in problems)
    category_count = Counter(p['category'] for p in problems)

    print("📊 LeetCode 刷题统计")
    print("=" * 50)
    print(f"总题目数: {total}")
    print()

    # 难度统计
    print("🎯 按难度统计:")
    for difficulty in ['Easy', 'Medium', 'Hard']:
        count = difficulty_count.get(difficulty, 0)
        percentage = (count / total * 100) if total > 0 else 0
        print(f"  {difficulty:<6}: {count:3d} ({percentage:5.1f}%)")
    print()

    # 分类统计（显示前10个）
    print("📚 按分类统计 (Top 10):")
    for category, count in category_count.most_common(10):
        percentage = (count / total * 100) if total > 0 else 0
        print(f"  {category:<20}: {count:3d} ({percentage:5.1f}%)")
    print()

    # 最近完成的题目
    recent_problems = sorted(problems, key=lambda x: x['mtime'], reverse=True)[:10]
    print("🕐 最近完成的题目:")
    for problem in recent_problems:
        import datetime
        date = datetime.datetime.fromtimestamp(problem['mtime']).strftime('%Y-%m-%d')
        print(f"  [{problem['number']:3d}] {problem['title']:<20} ({problem['difficulty']}, {date})")
    print()

    # 进度目标
    easy_target = 50
    medium_target = 100
    hard_target = 50

    easy_progress = difficulty_count.get('Easy', 0)
    medium_progress = difficulty_count.get('Medium', 0)
    hard_progress = difficulty_count.get('Hard', 0)

    print("🎖️  目标进度:")
    print(f"  Easy   : {easy_progress:3d}/{easy_target} ({easy_progress/easy_target*100:5.1f}%)")
    print(f"  Medium : {medium_progress:3d}/{medium_target} ({medium_progress/medium_target*100:5.1f}%)")
    print(f"  Hard   : {hard_progress:3d}/{hard_target} ({hard_progress/hard_target*100:5.1f}%)")


def print_category_stats(problems, category):
    """打印特定分类的统计"""
    filtered = [p for p in problems if p['category'] == category]
    if not filtered:
        print(f"❌ 没有找到分类 '{category}' 的题目")
        return

    print(f"📂 分类 '{category}' 统计:")
    print("=" * 50)
    print(f"题目总数: {len(filtered)}")

    difficulty_count = Counter(p['difficulty'] for p in filtered)
    for difficulty in ['Easy', 'Medium', 'Hard']:
        count = difficulty_count.get(difficulty, 0)
        print(f"  {difficulty}: {count}")

    print(f"\n题目列表:")
    for problem in sorted(filtered, key=lambda x: x['number']):
        print(f"  [{problem['number']:3d}] {problem['title']} ({problem['difficulty']})")


def print_difficulty_stats(problems, difficulty):
    """打印特定难度的统计"""
    filtered = [p for p in problems if p['difficulty'] == difficulty]
    if not filtered:
        print(f"❌ 没有找到难度 '{difficulty}' 的题目")
        return

    print(f"🎯 难度 '{difficulty}' 统计:")
    print("=" * 50)
    print(f"题目总数: {len(filtered)}")

    category_count = Counter(p['category'] for p in filtered)
    print("\n按分类统计:")
    for category, count in category_count.most_common(10):
        print(f"  {category}: {count}")

    print(f"\n题目列表:")
    for problem in sorted(filtered, key=lambda x: x['number']):
        print(f"  [{problem['number']:3d}] {problem['title']} ({problem['category']})")


def print_recent_stats(problems, days):
    """打印最近N天的统计"""
    import time
    from datetime import datetime, timedelta

    cutoff_time = time.time() - (days * 24 * 60 * 60)
    recent = [p for p in problems if p['mtime'] >= cutoff_time]

    if not recent:
        print(f"❌ 最近 {days} 天没有完成题目")
        return

    print(f"🕐 最近 {days} 天统计:")
    print("=" * 50)
    print(f"完成题目: {len(recent)}")

    difficulty_count = Counter(p['difficulty'] for p in recent)
    for difficulty in ['Easy', 'Medium', 'Hard']:
        count = difficulty_count.get(difficulty, 0)
        print(f"  {difficulty}: {count}")

    print(f"\n完成时间:")
    for problem in sorted(recent, key=lambda x: x['mtime'], reverse=True):
        date = datetime.fromtimestamp(problem['mtime']).strftime('%Y-%m-%d %H:%M')
        print(f"  {date} - [{problem['number']:3d}] {problem['title']} ({problem['difficulty']})")


def main():
    """主函数"""
    args = get_args()

    problems = scan_solutions()

    if args.category:
        print_category_stats(problems, args.category)
    elif args.difficulty:
        print_difficulty_stats(problems, args.difficulty)
    elif args.recent:
        print_recent_stats(problems, args.recent)
    else:
        print_statistics(problems, args)


if __name__ == "__main__":
    main()