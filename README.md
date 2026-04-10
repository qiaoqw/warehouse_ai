# Warehouse AI

数仓 AI 助手

## 功能模块

- **元数据管理 Agent**: 管理数据仓库的元数据，包括表结构、字段定义、数据血缘等
- **数据集成 Agent**: 负责数据的抽取、转换、加载(ETL)
- **数仓分层建设 Agent**: 构建数仓分层架构(ODS -> DWD -> DWS -> ADS)
- **数仓任务管理 Agent**: 管理数仓任务调度和依赖关系
- **指标建设 Agent**: 构建业务指标体系

## 快速开始

```bash
pip install -r requirements.txt
python main.py
```

## 项目结构

```
warehouse-ai/
├── agents/          # Agent 模块
├── config/          # 配置文件
├── tests/           # 测试
└── main.py         # 入口文件
```