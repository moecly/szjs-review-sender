# 深圳技师学院差评发送器

深圳技师学院问卷星差评批量提交工具

## 功能

向问卷星日志服务批量提交深圳技师学院差评数据，支持并发请求和日志记录。

## 环境要求

- Python 3.8+
- requests

## 安装

```bash
python -m venv venv
venv\Scripts\activate
pip install requests
```

## 使用

```bash
venv\Scripts\activate
python main.py
```

## 配置

- 代理: `127.0.0.1:10808` (可在 main.py 中修改)
- 请求次数: 1000 次 (可在 main.py 中修改)
- 日志输出: `request_log.txt`
