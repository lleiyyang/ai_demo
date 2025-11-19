#!/bin/bash

# LeetCode 练习项目快速开始脚本

echo "🚀 LeetCode 练习项目快速开始"
echo "=================================="

# 检查Python环境
if ! command -v python3 &> /dev/null; then
    echo "❌ 错误: 未找到 python3"
    exit 1
fi

echo "✅ Python3 环境检查通过"

# 显示项目结构
echo ""1·
echo "📁 项ed目结构:"
tree leetcode-practice 2>/dev/null || find leetcode-practice -type d | head -20

echo ""
echo "📋 可用命令:"
echo "1. 创建新题目:"
echo "   python3 scripts/create_problem.py <题号> <题目名称> <难度>"
echo "   例如: python3 scripts/create_problem.py 1 'Two Sum' Easy"
echo ""
echo "2. 查看进度统计:"
echo "   python3 scripts/progress_tracker.py"
echo "   python3 scripts/progress_tracker.py --difficulty Medium"
echo "   python3 scripts/progress_tracker.py --recent 7"
echo ""
echo "3. 运行测试:"
echo "   python3 solutions/401-500/474-ones-and-zeroes.py"

echo ""
echo "🎯 快速测试项目 (474题示例):"
python3 solutions/401-500/474-ones-and-zeroes.py

echo ""
echo "🎉 项目设置完成！开始刷题吧！"