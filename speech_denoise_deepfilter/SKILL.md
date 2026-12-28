# Speech Denoise — DeepFilterNet3（本地适配，糖糖 2026-12-21）

人声降噪：风扇/空调/街道/底噪明显的口播、配音、采访录音，先过这里再进
`video_sound_mix`（EQ/压缩/响度）或转写。`video_sound_mix` 没有神经降噪，
本技能补这一格，不重复。

## 来源与许可
- Rikorose/DeepFilterNet @ 7b14b89（2026-11-06）；代码**和模型权重**双许可
  MIT 或 Apache-2.0 任选，可商用（仓库 LICENSE/README 明示）。
- 不装 Python 版（需 torch+torchaudio 数百 MB）；用官方预编译 Rust 二进制
  `deep-filter` v0.5.6（x86_64 musl，35MB，内嵌 DeepFilterNet3 ONNX 模型），
  纯 CPU、无 GPU、无账号、无遥测、离线跑。脚本首次运行下载并 sha256 校验，
  缓存到 `~/.cache/deepfilternet/`；`DEEP_FILTER_BIN` 可指定已有二进制。
- 上游 Python 版的模型下载（`df/enhance.py` 从 GitHub raw 拉模型）与
  DNSMOS 评测脚本（可调 Azure 评分 API、需 key）**不用**，本技能不碰。

## 用法
```bash
S=~/workspace/custom-skills/speech_denoise_deepfilter/scripts
bash $S/denoise.sh 输入.mp4 输出_降噪.wav          # 全力降噪
bash $S/denoise.sh 输入.wav 输出.wav 15            # 温和版：限衰减 15dB
```
- 输入任意音视频（ffmpeg 抽轨转 48kHz 单声道 wav，deep-filter 只吃 48k wav）；
  输出 48kHz 单声道 wav。立体声音乐不要过这里——它只为人声设计，会吃乐器。
- `-D` 已默认开（补偿 STFT+lookahead 延迟，口型/卡点对齐不漂移）。
- 声音发水、发薄、齿音怪 → atten-lim 降到 12–20 再跑，别硬顶 100。
- 长录音分段跑（每段 ≤10 分钟）再拼，避免单次内存/失败全丢；拼回用 ffmpeg concat。
- 降噪后响度会掉，回到 `video_sound_mix` 做 -14 LUFS / true peak 收尾；
  转写前降噪通常有帮助，但满强度伪影偶尔反而伤 ASR——转写稿变差就换 15dB 版或原声。

## 实测（2026-12-21，VM CPU 无 GPU）
合成 flite 人声 + 白噪声（48kHz）：
- 纯噪声段 mean volume **-26.7 dB → -84.3 dB**；人声段 -15.2 → -18.5 dB（保留）。
- 3.26s 音频处理 0.45s，RTF 0.138（日志 `model type deepfilternet3 lookahead 2`）。
- 二进制 sha256 `70775e25…ef7da` 已钉在脚本里，校验不过不运行。
