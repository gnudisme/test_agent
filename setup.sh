#!/bin/bash

# Setup script cho Vietnamese Stock Market Agent

echo "🚀 Bắt đầu cài đặt Vietnamese Stock Market Agent..."

# Kiểm tra Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 không được cài đặt. Vui lòng cài đặt Python 3.8+"
    exit 1
fi

echo "✅ Python3 đã được cài đặt"

# Tạo virtual environment nếu chưa có
if [ ! -d "venv" ]; then
    echo "📦 Tạo virtual environment..."
    python3 -m venv venv
fi

# Kích hoạt virtual environment
echo "🔧 Kích hoạt virtual environment..."
source venv/bin/activate 2>/dev/null || source venv/Scripts/activate 2>/dev/null

# Cài đặt dependencies
echo "📚 Cài đặt dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Copy environment file nếu chưa có
if [ ! -f ".env" ]; then
    echo "📝 Tạo file cấu hình .env..."
    cp .env.example .env
    echo "⚠️  Vui lòng chỉnh sửa file .env và thêm OPENAI_API_KEY của bạn"
fi

echo "✅ Cài đặt hoàn tất!"
echo ""
echo "📋 Các bước tiếp theo:"
echo "1. Chỉnh sửa file .env và thêm OPENAI_API_KEY của bạn"
echo "2. Chạy demo: python demo.py"
echo "3. Hoặc chạy server API: python main.py"
echo ""
echo "🎯 Để test API: python test_agent.py"