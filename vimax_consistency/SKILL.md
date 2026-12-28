# ViMax Consistency（本地适配，糖糖 2026-12-21）

跨镜头人物一致性的方法层：先分镜、再关键帧、后视频；人物参考与上一镜画面沿依赖树传递。给 Nana 多段舞蹈/歌曲长视频用。与 `multishot_video_prompting`（单次生成内多镜头+身份逐字重复）、`muse_video_crew`（前期策划）互补，不替代。

## 来源与取舍

- 源：github.com/HKUDS/ViMax，**MIT**（Copyright 2025），v1.4.1。只学机制，未装原程序、未复制其代码。
- 不装原因：默认全付费 API——`configs/agent.example.yaml` 默认 OpenRouter `gpt-4o` + `gpt-image-2` + `veo-3.1-lite`，且每关键帧默认生成 **2 个候选**再用视觉模型挑选（费用翻倍）；依赖重（langchain/faiss-cpu/opencv/scenedetect/google-genai）；含 opt-in Bash 工具与 Web/TUI/MCP 全家桶。违反 free-only。
- 危险默认在本技能中硬关：无 API key、无网络、无 shell 工具、候选数默认 1、渲染前人工确认门。

## 学到的机制（已适配）

1. **DAG 流水线**：brief → characters → script → storyboard → shot_decomposition → **camera_tree** → frame_prompts → keyframes → video_clips → final。文本策划全部完成并确认后才进渲染，不边想边烧额度。
2. **camera_tree（核心增量）**：镜头不是平铺列表，而是依赖树——延续同一场景/机位的镜头以父镜头关键帧为参考继承人物与场景；无依赖的镜头可并行。父帧错了子帧全错，所以先审根镜头再放行子镜头（断点续跑时校验缓存的树）。
3. **人物参考先行**：先定人物肖像/参考图集，每镜按需选参考（reference selector），而不是每镜重新描述+重新抽卡。Nana 用已锁脸参考图，scope 写明只控脸。
4. **候选挑选降级为可选**：原版 2 候选+VLM 选优；免费版默认 1 候选，只有根镜头/封面帧才值得多抽，且用人工或已有视觉能力选，不为选优单独付费。
5. **单镜重生成**：改一镜 prompt 只重生该镜关键帧/片段，不整片重跑；产物按 session 目录归档，索引与产物分离。
6. **小计划默认**：模糊需求默认 1 场景 3–5 镜，不自动扩成大片。

## Nana 用法

- 每集先写 shot plan JSON（人物身份逐字串、每镜 parent、参考图、prompt），跑校验脚本，再逐段生成。
- 同一舞台延续段设 parent=上一段；换城市/换装的新段为新根，先审根帧脸与服装再续子段。
- 身份串在每镜 prompt 中逐字出现（脚本会查），与 multishot 的身份规则一致。

## 脚本

`scripts/shot_plan.py`（纯标准库，无网络）：校验 shot plan——身份逐字、parent 存在且无环、禁止 api_key 类字段、候选>1 警告；输出并行分组（按依赖深度）。

```bash
python3 scripts/shot_plan.py plan.json          # 校验+分组
python3 scripts/shot_plan.py --self-test        # 自测
```

plan.json 形如：`{"characters":{"nana":"<身份逐字串>"},"shots":[{"id":"s1","parent":null,"characters":["nana"],"prompt":"...<身份逐字串>...","candidates":1},{"id":"s2","parent":"s1",...}]}`
