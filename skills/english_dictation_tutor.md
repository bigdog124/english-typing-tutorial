# English Dictation Tutor (英语听写练习) - Skills 文档

## 1. 使用方式

### 启动应用
```bash
python english_typing_tutor.py
```

### 操作流程
1. **播放句子**：点击 `🔊播放句子 Ctrl+,` 按钮或按 `Ctrl+,` 快捷键，听句子
2. **输入句子**：在输入框中凭记忆输入听到的英文句子
3. **实时验证**：每输完一个单词（按空格），系统自动验证，错误单词红色高亮
4. **完成跳转**：全部正确后显示"✓ 完成！"，1.5秒后自动进入下一句
5. **查看原文**：忘记句子内容时，点击 `🔍显示原文 Ctrl+;` 查看原句
6. **导航**：使用 `◀ 上一句` / `下一句 ▶` 按钮或 `←` / `→` 方向键跳转

### 快捷键总览
| 快捷键 | 功能 |
|--------|------|
| `Ctrl+,` | 播放当前句子 |
| `Ctrl+;` | 显示/隐藏原文 |
| `←` | 上一句 |
| `→` | 下一句 |

---

## 2. 功能介绍

### 核心学习功能
- **TTS 听写模式**：用户先听句子，再凭记忆输入，模拟真实听写场景
- **单词级实时验证**：输入过程中实时检查每个已完成单词，错误立即红色高亮
- **智能完成检测**：检测到所有单词正确后自动跳转下一句并播放
- **上一句复习**：可随时返回之前句子重新练习

### 学习辅助
- **音标显示**：每个句子配有国际音标（IPA），帮助掌握正确发音
- **中文翻译**：显示句子的中文释义，辅助理解
- **原文查看**：忘记时可临时查看原句（按钮和快捷键）
- **自动播放**：切换句子后自动朗读，无需重复点击

### 界面特性
- **极简设计**：无多余边框和标题，内容优先
- **居中对齐**：音标和中文翻译居中显示，阅读更舒适
- **底部控制栏**：所有操作按钮集中在底部，布局紧凑

---

## 3. 架构设计

### 技术栈
- **语言**：Python 3
- **GUI 框架**：tkinter（Python 标准库，无需安装）
- **TTS 引擎**：pyttsx3（离线文本转语音，每次播放创建新引擎实例避免状态问题）

### 数据模型
```python
LESSON_CONTENT = [
    (sentence, phonetics, chinese_translation),
    # 11 个句子，新概念英语第三册第1课
]
```

### 核心类
```python
class EnglishDictationTutor:
    - __init__: 初始化窗口、状态、UI
    - _setup_ui: 构建界面布局
    - _reset_for_new_sentence: 重置界面到新句子状态
    - _validate_all_completed_words: 实时验证已完成单词
    - _play_sentence: 启动 TTS 播放（后台线程）
    - _speak_thread: TTS 线程执行函数
    - _toggle_sentence: 切换原文显示/隐藏
    - _prev_sentence / _force_next: 句子导航
    - _show_completion / _restart: 完成处理和重启
```

### 关键设计决策

#### 3.1 TTS 播放机制
**问题**：pyttsx3 引擎在第一次播放后进入"ended"状态，第二次调用会失效。  
**解决方案**：每次播放创建全新的引擎实例，并在独立线程中运行，避免阻塞 GUI。

#### 3.2 实时验证策略
- 监听 `KeyRelease` 和 `<<Modified>>` 事件
- 仅验证"已完成单词"（光标前的完整单词），排除当前正在输入的不完整单词
- 使用 `tag_add` 对错误单词添加红色背景高亮
- 当所有单词正确时，触发自动跳转

#### 3.3 快捷键系统
- **根级绑定**：`self.root.bind()` 处理全局快捷键
- **输入框级绑定**：`self.input_text.bind()` 确保焦点在输入框时快捷键仍有效
- **返回值处理**：lambda 中返回 `"break"` 阻止事件传播，避免干扰输入

#### 3.4 布局管理
- 使用 `pack()` 管理器，从上到下依次排列
- 底部控制栏使用 `ttk.Frame` 收纳所有按钮
- 帧引用存储在 `self.bottom_control_frame` 等属性中，避免依赖脆弱的 widget name 字符串

---

## 4. 安装的插件清单

### Python 依赖
| 包名 | 用途 | 安装命令 |
|------|------|----------|
| `pyttsx3` | 离线文字转语音（TTS） | `pip install pyttsx3` |

### 系统要求
- **Python 3.6+**（推荐 3.8+）
- **Windows/macOS/Linux** 均可运行（pyttsx3 支持多平台）
- 无需额外 GUI 库（tkinter 为 Python 标准库）

### 验证安装
```bash
# 检查 pyttsx3 是否安装
python -c "import pyttsx3; print('pyttsx3 OK')"

# 运行应用
python english_typing_tutor.py
```

### 故障排查
- **TTS 无声音**：检查系统音频输出，确认 pyttsx3 驱动正常（Windows 使用 SAPI5，macOS 使用 NSSpeechSynthesizer）
- **tkinter 缺失**：某些 Linux 发行版需单独安装（如 `sudo apt-get install python3-tk`）

---

## 5. 项目文件结构
```
FirstProject/
├── english_typing_tutor.py   # 主程序（单文件应用）
├── test_tts.py              # TTS 功能测试脚本
└── test_tts2.py             # 多线程 TTS 测试脚本
```

---

最后更新：2026-05-07
