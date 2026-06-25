# OpenDataLoader PDF Skill for WorkBuddy

> **非官方 Skill** | 本仓库是 [WorkBuddy](https://www.codebuddy.cn/) 的自定义 Skill，用于集成 OpenDataLoader PDF 解析工具。  
> **原始项目**：[opendataloader-project/opendataloader-pdf](https://github.com/opendataloader-project/opendataloader-pdf) (Apache 2.0 License)  
> **原始项目官网**：[https://opendataloader.org](https://opendataloader.org)

---

## 这是什么？

这是一个 WorkBuddy 的 **Skill 封装**，让你可以在 WorkBuddy 中直接调用 OpenDataLoader PDF 的文档解析能力，将 PDF 转换为 Markdown / JSON 等 AI 就绪格式。

- 原始项目：OpenDataLoader PDF（开源 PDF 解析器）
- 本仓库：WorkBuddy Skill 包装层（文档 + 脚本 + 配置）

---

## Output Formats

| Format | Use Case |
|--------|----------|
| **JSON** | Structured data with bounding boxes, semantic types |
| **Markdown** | Clean text for LLM context, RAG chunks |
| **HTML** | Web display with styling |
| **Annotated PDF** | Visual debugging — see detected structures ([sample](https://opendataloader.org/demo/samples/01030000000000)) |
| **Text** | Plain text extraction |

Combine formats: `format="json,markdown"`

## 原始项目亮点

| 特性 | 说明 |
|------|------|
| **速度** | 本地模式 60+ 页/秒（纯 CPU） |
| **精度** | 混合模式表格精度 0.928（行业第一） |
| **隐私** | 100% 本地运行，数据不出机器 |
| **格式** | Markdown、JSON（带 bbox）、HTML |
| **协议** | Apache 2.0 |

**详细对比见原始项目：** [https://github.com/opendataloader-project/opendataloader-pdf](https://github.com/opendataloader-project/opendataloader-pdf)

---

## 快速使用

### 1. 安装原始工具

```bash
pip install -U opendataloader-pdf
```

### 2. Python API

```python
import opendataloader_pdf

opendataloader_pdf.convert(
    input_path="document.pdf",
    output_dir="output/",
    format="markdown,json"
)
```

### 3. 批量转换脚本

```bash
python scripts/batch_convert.py ./docs/*.pdf -o output/
```

---

## 作为 WorkBuddy Skill 使用

将本仓库内容放入 WorkBuddy 的 skills 目录：

```
~/.workbuddy/skills/opendataloader-pdf/
├── SKILL.md          # 技能定义文档
├── scripts/          # 辅助脚本
│   └── batch_convert.py
└── references/       # 参考文档
```

---

## 许可证

- 本 Skill 包装层：MIT License（见 [LICENSE](LICENSE)）
- 原始项目 OpenDataLoader PDF：[Apache 2.0](https://github.com/opendataloader-project/opendataloader-pdf/blob/main/LICENSE)

原始项目地址：
- GitHub: https://github.com/opendataloader-project/opendataloader-pdf
- 文档: https://www.opendataloader.org/docs

---

## 免责声明

本仓库与 OpenDataLoader 项目官方团队无关，仅为方便 WorkBuddy 用户使用而创建的 Skill 封装。所有核心功能由 OpenDataLoader 项目提供。

如有问题，请先查阅 [原始项目文档](https://www.opendataloader.org/docs) 或 [原始项目 Issues](https://github.com/opendataloader-project/opendataloader-pdf/issues)。
