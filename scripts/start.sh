#!/bin/bash
# ============================================================
# Ave Mujica 声优推特订阅机器人 - 启动脚本
# ============================================================

cd "$(dirname "$0")/.."

echo "🎸 Ave Mujica & BanG Dream! 声优推特订阅机器人"
echo "================================================"

# 检查 Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 未安装，请先安装 Python3"
    exit 1
fi

# 检查虚拟环境
if [ ! -d "venv" ]; then
    echo "📦 创建虚拟环境..."
    python3 -m venv venv
fi

# 激活虚拟环境
source venv/bin/activate

# 安装依赖
echo "📦 检查依赖..."
pip install -r requirements.txt -q

# 检查 data 目录
if [ ! -d "data" ]; then
    mkdir -p data
    echo "📁 创建 data 目录"
fi

# 检查配置文件
if [ ! -f ".env" ]; then
    echo "⚠️ 配置文件 .env 不存在"
    echo "正在从 .env.dev 复制..."
    cp .env.dev .env
    echo "✅ 请编辑 .env 文件配置你的 QQ 号和代理"
fi

echo ""
echo "🚀 启动机器人..."
echo "================================================"

# 启动
python bot.py

