# 第 3 章 · 消息角色与多轮对话

来源为 DataCamp 课程第 3 章课件，括号中的页码对应 PDF。 [课程页面](https://www.datacamp.com/courses/working-with-the-openai-api)

## 消息角色（第 2–11 页）

| 角色 | 在课程和项目中的作用 |
| --- | --- |
| `system` | 设定每轮都适用的身份、语气、答复范围及格式 |
| `user` | 提供本轮问题、指令或待处理内容 |
| `assistant` | 记录模型回复，也可由开发者预写成示例 |

课程用系统消息说明助手的职责边界。上线时，权限检查、输入验证和输出检查仍由应用实现。较新的模型还提供 `developer` 角色，巴黎练习按题目要求以 `system` 开场。 [Chat Completions 消息定义](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create)

## 用消息示范输入输出（第 13–18 页）

先放系统消息，再排列一组或多组 `user → assistant` 示例，最后追加真实用户问题。这样可以用完整问答展示语气、结构或回答粒度。实际回复和示范回复都用 `assistant`，区别在于前者来自 API，后者由开发者预先编写。

## 维护多轮历史（第 20–28 页）

1. 初始化 `conversation = [{"role": "system", "content": ...}]`。
2. 追加当前用户问题，把已有历史作为 `messages` 一起发送。
3. 提取回复文本，追加一条 `assistant` 消息。
4. 处理下一问时重复步骤 2、3。像「把刚才的回答缩成一句话」这样的追问，可以引用已发送的历史。

每轮都会重新发送这段历史，因此轮数增多会占用更多上下文和输入 token。较长的会话可以保留最近相关消息，或压缩较早内容。

巴黎练习把相同流程用于旅行问答。三轮请求分别发送 2、4、6 条消息，最后返回含 7 条消息的列表。可以在同一次 CLI 调用里顺序传入有关联的问题，验证第二问能否理解「那里」指哪个地点。 [巴黎旅行助手](../paris_guide.py)
