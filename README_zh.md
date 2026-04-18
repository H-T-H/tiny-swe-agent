# tiny-swe-agent

## 简介

tiny-swe-agent 是一个蝇量级coding agent，设计上参考了[mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent) 

## 特点

- 代码量极小，总代码量约为200行python代码，适合阅读和修改

## 系统结构

```text
tiny-swe-agent/
├── src/
│   ├── agent.py      # 主循环、消息管理、工具调用
│   ├── model.py      # 模型请求封装（Responses API）
│   ├── env.py        # 命令执行环境（subprocess）
│   ├── tools.py      # 工具定义（bash schema）
│   ├── config.py     # 模型配置与 API Key 读取
│   ├── prompt.py     # 提示词模板
│   └── cli.py        # 命令行入口
├── requirements.txt
├── README.md
└── README_zh.md
```

## 运行环境

- Python 3.10 及以上
- 可用的 OpenAI-compatible 的模型服务

## 安装

```bash
cd tiny-swe-agent
pip install -r requirements.txt
```

## 配置

当前配置位于 [src/config.py](src/config.py)。

必须设置环境变量：

```bash
export TINY_AGENT_API_KEY="your-api-key"
```

说明：
- `api_key` 从 `TINY_AGENT_API_KEY` 读取
- 模型名、`base_url`、请求超时等参数可在 `src/config.py` 中调整

## 启动方式

### CLI 启动

```bash
python src/cli.py
```

### Docker 运行

```bash
cd tiny-swe-agent
docker build -t tiny-swe-agent:latest .
docker run --rm -it -e TINY_AGENT_API_KEY="your-api-key" tiny-swe-agent:latest
```

### 代码调用

```python
from agent import agent

a = agent()
a.run("请分析当前仓库结构并给出改进建议")
a.continue_run("请根据建议修改 README")
```

## 执行流程

1. `agent.run(issue)` 写入 system/user 消息并进入循环
2. `model.query(messages)` 请求模型
3. 若模型返回 `bash` 函数调用：
   - `env.run_command(command)` 执行命令
   - 将结果作为 `function_call_output` 回填给模型
4. 重复执行直到模型输出 `echo COMPLETE_TASK`

## 已知约束

- 本项目会执行模型生成的 shell 命令，建议仅在隔离或可控环境中运行
- `model.py` 当前对请求超时采用持续重试策略
- 任务结束依赖模型输出 `echo COMPLETE_TASK` 约定
