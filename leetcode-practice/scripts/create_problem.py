#!/usr/bin/env python3
"""
创建新题目解答的脚本
用法: python3 create_problem.py <题目编号> <题目名称> <难度>
示例: python3 create_problem.py 1 "Two Sum" Easy
"""

import os
import sys
import argparse
from datetime import datetime
from pathlib import Path


def get_args():
    """获取命令行参数"""
    parser = argparse.ArgumentParser(description='创建LeetCode题目解答文件')
    parser.add_argument('number', type=int, help='题目编号')
    parser.add_argument('title', type=str, help='题目名称')
    parser.add_argument('difficulty', choices=['Easy', 'Medium', 'Hard'], help='题目难度')
    parser.add_argument('--language', default='python', choices=['python', 'java', 'cpp'],
                       help='编程语言 (默认: python)')
    return parser.parse_args()


def create_slug(title):
    """根据题目名称生成文件名友好的slug"""
    # 转换为小写，替换空格和特殊字符
    import re
    slug = title.lower()
    slug = re.sub(r'[^a-z0-9\s-]', '', slug)
    slug = re.sub(r'\s+', '-', slug)
    slug = slug.strip('-')
    return slug


def get_range_folder(number):
    """根据题号返回对应的范围文件夹"""
    if number <= 100:
        return "1-100"
    elif number <= 200:
        return "101-200"
    elif number <= 300:
        return "201-300"
    elif number <= 400:
        return "301-400"
    elif number <= 500:
        return "401-500"
    elif number <= 600:
        return "501-600"
    elif number <= 700:
        return "601-700"
    elif number <= 800:
        return "701-800"
    elif number <= 900:
        return "801-900"
    elif number <= 1000:
        return "901-1000"
    else:
        return "1001+"


def get_template_content(template_path, **kwargs):
    """读取模板文件并替换占位符"""
    if not os.path.exists(template_path):
        print(f"错误: 模板文件 {template_path} 不存在")
        return None

    with open(template_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 替换模板变量
    for key, value in kwargs.items():
        placeholder = f"{{{key}}}"
        content = content.replace(placeholder, str(value))

    return content


def create_solution_files(args):
    """创建解答文件"""
    project_root = Path(__file__).parent.parent
    slug = create_slug(args.title)

    # 生成文件名
    python_filename = f"{args.number:03d}-{slug}.py"
    markdown_filename = f"{args.number:03d}-{slug}.md"

    # 设置目录路径（按题号范围分类）
    range_folder = get_range_folder(args.number)
    range_dir = project_root / "solutions" / range_folder

    # 创建目录
    range_dir.mkdir(parents=True, exist_ok=True)

    # 根据语言设置模板变量
    if args.language == 'cpp':
        cpp_template_vars = {
            'number': args.number,
            'title': args.title,
            'difficulty': args.difficulty,
            'category': range_folder,
            'slug': slug,
            'date': datetime.now().strftime('%Y-%m-%d'),
            'language': 'C++',
            'approach': '待补充解题思路...',
            'time_complexity': '待分析',
            'space_complexity': '待分析',
            'return_type': 'int',
            'method_name': 'solve',
            'method_params': 'vector<string>& strs, int m, int n',
            'default_return_value': '0',
            'test_case_1': 'auto result1 = solution.solve({"10", "0001", "111001", "1", "0"}, 5, 3);\n    assert(result1 == 4);',
            'test_case_2': 'auto result2 = solution.solve({"10", "0", "1"}, 1, 1);\n    assert(result2 == 2);',
            'test_case_3': 'auto result3 = solution.solve({"0","0","1","1"}, 2, 2);\n    assert(result3 == 4);',
            'analysis_code': '// TODO: 添加分析代码',
            'example_usage': 'vector<string> example = {"10", "0001", "111001", "1", "0"};\n    int result = solution.solve(example, 5, 3);\n    cout << "示例结果: " << result << endl;'
        }
    else:
        # Python模板变量
        cpp_template_vars = {
            'number': args.number,
            'title': args.title,
            'difficulty': args.difficulty,
            'category': range_folder,
            'slug': slug,
            'date': datetime.now().strftime('%Y-%m-%d'),
            'language': 'Python3',
            'approach': '待补充解题思路...',
            'time_complexity': '待分析',
            'space_complexity': '待分析',
            'return_type': 'List[int] | int | bool | None',
            'method_name': 'solution',
            'method_params': 'nums: List[int], target: int',
            'test_case_1': '# TODO: 添加测试用例1',
            'test_case_2': '# TODO: 添加测试用例2',
            'test_case_3': '# TODO: 添加测试用例3',
            'problem_description': '# TODO: 添加题目描述',
            'example_input': '# TODO: 添加示例输入',
            'example_output': '# TODO: 添加示例输出',
            'solution_approach': '# TODO: 添加解题思路',
            'reflections': '# TODO: 添加心得体会'
        }

    # 根据语言创建解答文件
    if args.language == 'python':
        python_template = project_root / "templates" / "solution_template.py"
        python_content = get_template_content(python_template, **cpp_template_vars)

        if python_content:
            # 在范围目录中创建文件
            python_file_path = range_dir / python_filename
            with open(python_file_path, 'w', encoding='utf-8') as f:
                f.write(python_content)

            print(f"✅ 创建Python文件: {python_file_path}")

    elif args.language == 'cpp':
        cpp_filename = f"{args.number:03d}-{slug}.cpp"
        cpp_template = project_root / "templates" / "solution_template.cpp"
        cpp_content = get_template_content(cpp_template, **cpp_template_vars)

        if cpp_content:
            # 在范围目录中创建文件
            cpp_file_path = range_dir / cpp_filename
            with open(cpp_file_path, 'w', encoding='utf-8') as f:
                f.write(cpp_content)

            print(f"✅ 创建C++文件: {cpp_file_path}")

    # 创建Markdown说明文件
    markdown_template = project_root / "templates" / "problem_template.md"
    markdown_content = get_template_content(markdown_template, **template_vars)

    if markdown_content:
        # 在范围目录中创建文件
        markdown_file_path = range_dir / markdown_filename
        with open(markdown_file_path, 'w', encoding='utf-8') as f:
            f.write(markdown_content)

        print(f"✅ 创建Markdown文件: {markdown_file_path}")

    return True


def update_progress(args):
    """更新进度文件"""
    project_root = Path(__file__).parent.parent
    progress_file = project_root / "docs" / "progress.md"

    progress_file.parent.mkdir(parents=True, exist_ok=True)

    # 如果进度文件不存在，创建它
    if not progress_file.exists():
        initial_content = """# 刷题进度

## 统计信息
- 总题目数: 0
- 已完成: 0
- 简单: 0
- 中等: 0
- 困难: 0

## 已完成题目列表

| 编号 | 题目 | 难度 | 分类 | 完成日期 |
|------|------|------|------|----------|

## 刷题心得

"""
        with open(progress_file, 'w', encoding='utf-8') as f:
            f.write(initial_content)

    # 添加新题目到进度列表
    with open(progress_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # 在表格前添加新行
    new_line = f"| {args.number} | {args.title} | {args.difficulty} | {args.category} | {datetime.now().strftime('%Y-%m-%d')} |\n"

    # 查找表格位置并插入
    table_start = content.find("| 编号 | 题目 |")
    if table_start != -1:
        table_end = content.find("\n\n", table_start)
        if table_end == -1:
            table_end = len(content)

        # 找到表格行开始位置（跳过表头）
        line_start = content.find("\n", content.find("---", table_start)) + 1
        if line_start > table_start:
            content = content[:line_start] + new_line + content[line_start:]

    with open(progress_file, 'w', encoding='utf-8') as f:
        f.write(content)

    print(f"✅ 更新进度文件: {progress_file}")


def main():
    """主函数"""
    args = get_args()

    print(f"🚀 创建题目解答...")
    print(f"题目编号: {args.number}")
    print(f"题目名称: {args.title}")
    print(f"难度: {args.difficulty}")
    print(f"分类: {args.category}")
    print(f"编程语言: {args.language}")
    print("-" * 50)

    # 创建解答文件
    if create_solution_files(args):
        # 更新进度
        update_progress(args)
        print("-" * 50)
        print("🎉 题目解答文件创建完成!")
        print("\n下一步:")
        print("1. 编辑Python/Java文件实现解决方案")
        print("2. 编辑Markdown文件添加详细说明")
        print("3. 运行测试验证解答正确性")
    else:
        print("❌ 创建失败!")
        sys.exit(1)


if __name__ == "__main__":
    main()