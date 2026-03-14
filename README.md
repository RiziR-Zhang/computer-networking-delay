# Network Delay Simulation

本项目通过 Python 脚本 `drawing.py`，模拟并可视化数据报在网络传输中的平均延迟，展示延迟随负载强度 (nL/R) 变化的趋势。

## 文件说明
- `drawing.py`：主程序，生成不同强度和时长下的平均延迟曲线图。

## 快速开始
1. 安装依赖：
   ```bash
   pip install -r requirements.txt
   ```
2. 运行脚本：
   ```bash
   python drawing.py
   ```

## 依赖环境
- Python 3.7+
- 依赖包见 requirements.txt

## 功能简介
- 随机生成数据报到达时间，模拟不同强度下的网络传输。
- 计算并绘制平均延迟随强度变化的曲线。

## 结果展示
运行后会弹出 matplotlib 图形窗口，展示不同时间长度下的平均延迟曲线。

---

如有问题欢迎反馈。
