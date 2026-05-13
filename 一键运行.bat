@echo off
chcp 65001 >nul
title 弗兰克-赫兹实验数据处理程序

echo ==========================================
echo       弗兰克-赫兹实验绘图自动运行脚本
echo ==========================================
echo.
echo 正在检查或安装必要的环境组件（需要联网），请耐心等待...
pip install pandas matplotlib scipy openpyxl -i https://pypi.tuna.tsinghua.edu.cn/simple

echo.
echo 环境准备完毕！正在读取 data.xlsx 并生成图表...
python data_proc.py

echo.
echo ==========================================
echo 运行结束！如果一切正常，已经生成了 fh_curve.pdf。
echo ==========================================
pause
