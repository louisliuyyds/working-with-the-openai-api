# 第 2 章 · 文本任务与提示设计

来源为 DataCamp 课程第 2 章课件，括号中的页码对应 PDF。 [课程页面](https://www.datacamp.com/courses/working-with-the-openai-api)

## 问答、改写与摘要（第 2–6 页）

- 问答时，直接给出问题。改写时，指定要更新的字段，例如姓名、代词和职位。摘要时，可以规定条数、长度和关注点，例如用三点概括客服聊天中的问题与解决过程。
- 把指令和待处理文本清楚分开。写内容生成提示时，给出受众、语气、素材和交付格式。用同一组输入比较改写前后的提示效果。

## Token、长度和费用（第 7–11 页）

- Token 是模型处理的文本单位。词、标点及汉字会按分词器拆分，一个单词可能对应多个 token。 [OpenAI Tokenizer](https://platform.openai.com/tokenizer)
- `max_completion_tokens` 为单次生成设定上限。上限过低可能把句子截断，检查响应的 `finish_reason`。启用推理的模型，其推理 token 也计入上限。
- 课件示例用实际输入 token 和设定的输出上限估算开销。请求结束后可以用 `usage.prompt_tokens` 和 `usage.completion_tokens` 看实际用量。基本估算为「输入 token × 输入单价 + 输出 token × 输出单价」。价格表通常按百万 token 报价，启用缓存时还要按对应费率计算。 [Chat Completions 参考](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create) · [OpenAI API 定价](https://openai.com/api/pricing/)

## 生成文本与温度（第 13–18 页）

- 课件用广告语和产品介绍演示生成任务。给定产品特点与目标读者后，检查输出是否保留事实、符合语气、覆盖要求。
- `temperature` 在支持它的模型上控制采样。较低的值偏向概率高的输出，适合格式固定的问答。较高的值增加表达变化，可用于发散构思。设为 `0.0` 仍可能得到有差异的输出。
- 巴黎项目用 `temperature=0.0` 和 `max_completion_tokens=100`。前者减少变化，后者限制每轮生成预算。

## 用示例引导模型（第 20–28 页）

| 方式 | 输入示例数 | 用法 |
| --- | --- | --- |
| Zero-shot | 0 | 说明任务、标签范围和输出结构 |
| One-shot | 1 | 加入一组输入与期望输出，示范格式或尺度 |
| Few-shot | 多个 | 用有代表性的例子说明标签尺度和边界情况 |

课件用 1–5 分的情感分类和动物栖息地分类展示示例的作用。对于介于负面与中性之间的评价，可以提供边界样例，降低评分尺度漂移。对于固定类别，可用示例规定输出只包含类别名。加入示例后，再用未出现在提示里的输入检查效果。
