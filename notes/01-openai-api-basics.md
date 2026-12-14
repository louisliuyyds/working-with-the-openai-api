# 第 1 章 · OpenAI API 入门

来源为 DataCamp 课程第 1 章课件，括号中的页码对应 PDF。 [课程页面](https://www.datacamp.com/courses/working-with-the-openai-api)

## 从界面到 API（第 11–28 页）

- OpenAI 是提供模型与服务的公司。ChatGPT 是面向用户的产品，适合作为个人交互界面。OpenAI API 允许 Python 程序把模型接入产品与工作流。
- API 按请求与响应工作。应用发送模型名称、输入内容和生成参数，服务端执行请求并返回结果。商品描述生成或客服摘要都可以嵌入已有流程。

## 端点、鉴权与用量（第 30–40 页）

- 端点规定请求的用途及输入输出结构。本课程主要用 Chat Completions 处理文本问答，SDK 入口为 `client.chat.completions.create(...)`。
- DataCamp 练习环境已配置访问。独立运行时，从 OpenAI 平台创建自己的项目 Key，放入 `OPENAI_API_KEY` 环境变量或被 Git 忽略的本地 `.env`，然后用 `OpenAI()` 建立客户端。
- 费用依模型及输入、输出用量而定。查看当前价格和项目账单。 [OpenAI API 定价](https://openai.com/api/pricing/)

## 构造请求与读取结果（第 41–62 页）

以下代码用本仓库的默认模型重写课件中的单轮问答流程。

```python
from openai import OpenAI

with OpenAI() as client:
    response = client.chat.completions.create(
        model="gpt-6-luna",
        reasoning_effort="none",
        messages=[{"role": "user", "content": "What is an API endpoint?"}],
    )

print(response.choices[0].message.content)
```

| 字段 | 用途 |
| --- | --- |
| `model` | 指定模型 |
| `messages` | 按顺序传入包含 `role` 和 `content` 的消息 |
| `response.choices[0].message.content` | 读取第一个候选的回复文本 |
| `response.choices[0].finish_reason` | 检查完成原因，例如 `stop` 或因长度上限而结束的 `length` |
| `response.usage` | 查看输入、输出与合计 token 数（可用时） |

课件示例使用 `gpt-4o-mini`。本仓库使用其官方替代型号 `gpt-6-luna`。 [OpenAI 模型停用公告](https://developers.openai.com/api/docs/deprecations) · [Chat Completions 参考](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create)
