## 设计与技术架构
默认单用户命令行。麦克风（PortAudio）/WAV → PCM16 单声道 16 kHz → 20 ms 音量门限、短前导缓存、静音端点和最长话轮 → FunASR paraformer-zh-streaming → 增量文本/最终文本。静音阈值可按麦克风调整。每段独立识别缓存，尾块显式 is_final。队列溢出报告错误。
听写只初始化 ASR。对话使用本地 Ollama /api/chat（qwen3:4b、think=false、num_ctx=4096、有限历史）→ 回答文本 → Qwen3-TTS-12Hz-0.6B-CustomVoice（Vivian）→ 播放。采集和播放半双工。文件输入复用分段器。原始音频和对话默认只在内存中。
## 取舍
选择 CLI 以复用宿主音频和文件输入，部署简单；WSL 需可用 WSLg/PulseAudio 桥。需要多用户或远程客户端时重审 WebSocket 网页。按话轮合成降低复杂度，首响包含整段生成时间；真机测量后再决定是否按句并行合成。CPU ASR 与 GPU TTS/LLM 减少显存竞争，CPU 落后实时速度时可切换 ASR 设备。门限分段在持续噪声下受限，可按样本评估神经 VAD。
## 实施与验证顺序
A1 → WAV/麦克风适配器、端点及流式缓存 → 确认两段和尾块。A2 → 最终文本路由、历史和播放 → 检查暂停与恢复顺序。A3 → 真实模型样本与参考词 → 断言识别内容、回答与音频。
