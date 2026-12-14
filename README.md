# Working with the OpenAI API

DataCamp 课程学习笔记与结课项目。项目用 Python 和 OpenAI Chat Completions 实现巴黎旅行助手，逐轮回答埃菲尔铁塔到卢浮宫的驾车距离、凯旋门的位置，以及卢浮宫值得看的艺术品。也可以从命令行传入自己的问题。

Python CLI for the DataCamp Paris travel guide project. It answers the three original questions or a custom list and passes earlier turns as context.

## 运行项目

需要 Python 3.10+ 和有 API 用量额度的 OpenAI 项目。每个问题会发起一次 Chat Completions 请求，API 用量由 Key 所属项目计费。 [OpenAI 快速上手](https://developers.openai.com/api/docs/quickstart)

```bash
git clone https://github.com/louisliuyyds/working-with-the-openai-api.git
cd working-with-the-openai-api
python -m venv .venv
```

使用虚拟环境的 Python 安装依赖，并复制密钥模板。

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

**macOS / Linux**

```bash
.venv/bin/python -m pip install -r requirements.txt
cp .env.example .env
```

从 [OpenAI API Keys](https://platform.openai.com/api-keys) 创建自己的 Key，填入本地 `.env` 的 `OPENAI_API_KEY=`。也可以直接设置同名环境变量，优先级高于 `.env`。Git 忽略本地 `.env`，仓库里只有空白模板。

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe paris_guide.py
.\.venv\Scripts\python.exe paris_guide.py "What is the Musée d’Orsay known for?" "What artwork should I see there first?"
```

**macOS / Linux**

```bash
.venv/bin/python paris_guide.py
.venv/bin/python paris_guide.py "What is the Musée d’Orsay known for?" "What artwork should I see there first?"
```

程序按顺序输出 `Q:` 和 `A:`。驾车距离会随路线变化，展品陈列也可能变动。

## 项目实现

- `build_conversation()` 返回由 `role` 和 `content` 字典组成的 `conversation`。首条是 `system` 消息，每轮追加一个 `user` 和一个 `assistant`，三轮结束后共七条消息。每次请求都携带当前历史，后续问题可以引用之前的回答。
- 每轮使用 `temperature=0.0` 和 `max_completion_tokens=100`。默认模型为 `gpt-6-luna`，配合 `reasoning_effort="none"` 使用自定义温度。原练习的 `gpt-4o-mini` 计划于 2027 年 1 月 14 日停止服务。 [模型迁移说明](https://developers.openai.com/api/docs/deprecations) · [GPT-6 参数兼容性](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6-astra)
- 初稿的 `chat.get(content)` 会把 `content` 当变量查找。现在直接读取 `message["content"]`，终端只显示问答，并对缺少密钥、请求失败和空回复给出提示。

需要在其他 Python 代码中复用时，可以传入已配置的 SDK 客户端。

```python
from openai import OpenAI
from paris_guide import build_conversation

with OpenAI() as client:
    conversation = build_conversation(client, ["Where is the Arc de Triomphe?"])
```

作为模块导入时，`OpenAI()` 从调用方环境读取 `OPENAI_API_KEY`。`.env` 的加载由 CLI 入口负责。

### 离线验证

使用同一个虚拟环境运行 `python -m unittest discover -s tests -v`。测试通过 OpenAI SDK 的模拟 HTTP 传输检查三轮请求、参数和终端输出，无需 API Key。

## 中文课程笔记

| 章节 | 内容 |
| --- | --- |
| [第 1 章](notes/01-openai-api-basics.md) | API、鉴权、Chat Completions 请求和响应 |
| [第 2 章](notes/02-text-and-prompting.md) | 文本处理、token 和费用、温度、示例提示 |
| [第 3 章](notes/03-multi-turn-conversations.md) | 消息角色、结构化示例、多轮对话 |

课程与项目来源为 [Working with the OpenAI API](https://app.datacamp.com/learn/courses/working-with-the-openai-api) 和 [Planning a Trip to Paris with the OpenAI API](https://app.datacamp.com/learn/projects/1849)。笔记按课件页码索引，课件版权归原权利人所有。仓库的原创代码采用 [MIT 许可](LICENSE)。
