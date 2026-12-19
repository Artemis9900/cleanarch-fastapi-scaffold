# cleanarch-fastapi-scaffold（独立重写版）

基于上游仓库 [Amirrdoustdar/fastclean](https://github.com/Amirrdoustdar/fastclean)（MIT）描述用途的独立最小实现：命令行生成采用清洁架构分层的 FastAPI 项目骨架。

## 功能

- `create <输出目录> [--name 项目名]`：生成分层目录骨架；
- 项目名自动规范化为合法 Python 包名；
- 生成健康检查入口、配置占位模块、模板依赖清单与 `.gitignore`。

## 目录结构

```
fastclean/
├── fastclean/
│   ├── __init__.py
│   ├── cli.py        # click 命令行入口
│   └── core.py       # 骨架生成纯函数
├── tests/
│   └── test_scaffold.py
├── requirements.txt
├── dev-requirements.txt
└── run_test.sh
```

## 安装与运行

```bash
pip install -r requirements.txt
pip install -r dev-requirements.txt

# 生成骨架
python3 -m fastclean.cli create ./my-project --name "My Project"

# 运行验收测试
bash run_test.sh
```

## 与原项目的关系

本仓库为独立重写，未复制上游源码；最小版本不包含 Docker 模板、ORM 模型与自动 CRUD 生成。上游许可证为 MIT，本实现沿用 MIT 口径。

## 限制

- 测试只校验生成文件结构与 Python 语法可编译，不在本地启动 FastAPI 服务；
- 生成模板中的框架版本需在实际使用时按当前生态锁定。
