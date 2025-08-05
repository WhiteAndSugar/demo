# 习惯打卡应用

一个简单的习惯打卡Web应用，支持记录习惯、打卡记录和大模型分析。

## 功能特性

- 添加和管理习惯
- 记录每日打卡
- 查看打卡历史
- 使用大模型分析习惯完成情况并提供改进建议

## 技术栈

- 后端：Python FastAPI
- 数据库：PostgreSQL
- 前端：HTML, CSS, JavaScript
- 大模型：DeepSeek API

## 安装和运行

1. 安装依赖：
```bash
uv sync
```

2. 运行应用：
```bash
uv run main.py
```

3. 访问应用：
打开浏览器访问 http://localhost:8000

## API端点

- `GET /habits/` - 获取所有习惯
- `POST /habits/` - 创建新习惯
- `GET /habits/{habit_id}` - 获取特定习惯
- `PUT /habits/{habit_id}` - 更新习惯
- `DELETE /habits/{habit_id}` - 删除习惯
- `GET /records/` - 获取所有记录
- `POST /records/` - 创建新记录
- `GET /records/{record_id}` - 获取特定记录
- `PUT /records/{record_id}` - 更新记录
- `DELETE /records/{record_id}` - 删除记录
- `GET /habits/{habit_id}/records` - 获取特定习惯的所有记录
- `GET /habits/{habit_id}/analysis` - 分析特定习惯

## 目录结构

```
demo/
├── main.py          # 应用入口文件
├── config.py        # 配置文件
├── database.py      # 数据库连接和模型
├── models.py        # Pydantic模型
├── crud.py          # 数据库操作
├── analysis.py      # 大模型分析
├── static/          # 静态文件
│   ├── index.html   # 主页面
│   ├── style.css    # 样式文件
│   └── script.js    # JavaScript文件
├── pyproject.toml   # 项目配置
├── uv.toml          # uv配置
├── .env             # 环境变量
└── README.md        # 说明文档
```
