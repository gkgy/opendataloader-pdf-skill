---
name: opendataloader-pdf
skill: opendataloader-pdf
description: "OpenDataLoader PDF 解析工具 - 本地高性能PDF转Markdown/JSON，支持AI就绪的文档解析，无需GPU，100%本地运行。适用于RAG、文档理解、表格提取等场景。"
description_zh: "OpenDataLoader PDF 解析工具 - 本地高性能PDF转Markdown/JSON"
description_en: "OpenDataLoader PDF - Local high-performance PDF to Markdown/JSON parser"
version: 1.0.0
homepage: https://github.com/opendataloader-project/opendataloader-pdf
allowed-tools: Read,Write,Bash,Glob,Skill
metadata:
  clawdbot:
    emoji: "📄"
    requires:
      bins:
        - python3
        - pip
      packages:
        - opendataloader-pdf
    install:
      - package-manager: pip
        command: "pip install -U opendataloader-pdf"
      - package-manager: pip
        command: "pip install -U 'opendataloader-pdf[hybrid]'"  # hybrid mode
display_name: "opendataloader-pdf"
display_name_en: "opendataloader-pdf"
visibility: "public"
---

# OpenDataLoader PDF Skill

OpenDataLoader PDF 是一个面向 AI 应用的开源 PDF 解析器，将 PDF 转换为结构化的 Markdown 和 JSON 格式，支持 RAG、文档理解等场景。

> **核心优势：** 100% 本地运行、无需 GPU、60+ 页/秒、表格精度 0.928（行业第一）、支持混合模式（AI增强）

## 何时使用

**使用 OpenDataLoader 的场景：**
- 🔍 RAG 流水线文档预处理
- 📊 PDF 表格提取和结构保持
- 📝 多列布局文档的正确阅读顺序解析
- 🖼️ 扫描件 OCR（80+ 语言支持）
- 🔒 隐私敏感场景（数据不出本地）
- ⚡ 大批量 PDF 处理（60+ 页/秒）

## 快速开始

### 1. 安装

```bash
# 基础版本（本地模式，纯CPU）
pip install -U opendataloader-pdf

# 混合模式（本地+AI后端，复杂文档用）
pip install -U "opendataloader-pdf[hybrid]"
```

### 2. Python API 使用

```python
import opendataloader_pdf

# 基础转换（Markdown 输出）
opendataloader_pdf.convert(
    input_path="document.pdf",
    output_dir="output/",
    format="markdown"
)

# 多格式输出
opendataloader_pdf.convert(
    input_path=["file1.pdf", "file2.pdf"],
    output_dir="output/",
    format="markdown,json,html"
)

# 混合模式（复杂表格/扫描件/公式）
opendataloader_pdf.convert(
    input_path="document.pdf",
    output_dir="output/",
    format="json",
    hybrid_mode="hybrid"  # 或 "docling-fast"
)
```

### 3. CLI 使用

```bash
# 基础转换
opendataloader-pdf input.pdf --output-dir output/

# 指定格式
opendataloader-pdf input.pdf --output-dir output/ --format markdown,json

# 批量处理文件夹
opendataloader-pdf ./docs/ --output-dir output/ --format markdown

# 混合模式（需先启动后端）
opendataloader-pdf-hybrid --port 5002  # 启动后端
opendataloader-pdf --hybrid docling-fast input.pdf  # 使用混合模式
```

## 输出格式

### Markdown 输出
- 保持文档结构（标题、段落、表格、列表）
- 正确的阅读顺序（多列布局）
- 图片提取为外部文件或 Base64 嵌入

### JSON 输出（推荐用于 RAG）
```json
{
  "pages": [
    {
      "page_number": 1,
      "elements": [
        {
          "type": "heading",
          "level": 1,
          "text": "标题",
          "bbox": [x0, y0, x1, y1]
        },
        {
          "type": "paragraph",
          "text": "正文内容",
          "bbox": [x0, y0, x1, y1]
        },
        {
          "type": "table",
          "rows": [["单元格1", "单元格2"]],
          "bbox": [x0, y0, x1, y1]
        }
      ]
    }
  ]
}
```

## 高级用法

### 自定义配置

```python
import opendataloader_pdf

config = {
    "ocr": {
        "languages": ["chi_sim", "eng"],  # 中文+英文
        "dpi": 300
    },
    "table_extraction": {
        "mode": "advanced"  # 简单/复杂/无边框表格
    },
    "image_extraction": {
        "mode": "base64",  # 或 "external"
        "min_size": 100
    }
}

opendataloader_pdf.convert(
    input_path="document.pdf",
    output_dir="output/",
    format="json",
    config=config
)
```

### LangChain 集成

```python
from langchain_community.document_loaders import OpenDataLoaderPDFLoader

loader = OpenDataLoaderPDFLoader("document.pdf")
docs = loader.load()
```

### 混合模式后端启动

```bash
# 启动混合模式后端（本地 AI 服务）
opendataloader-pdf-hybrid --port 5002 --host 0.0.0.0

# 处理时指定使用混合模式
opendataloader-pdf --hybrid docling-fast --port 5002 input.pdf
```

## 性能对比

| 模式 | 速度 | 适用场景 | 精度 |
|------|------|---------|------|
| 本地模式 | 60+ 页/秒 | 标准数字PDF | 高 |
| 混合模式 | 2+ 页/秒 | 扫描件/复杂表格/公式 | 极高（0.928表格精度） |

**与竞品对比（200份真实文档基准）：**

| 工具 | 综合得分 | 表格精度 | 速度/页 |
|------|---------|---------|--------|
| **OpenDataLoader [hybrid]** | **0.907** | **0.928** | 0.463s |
| nutrient | 0.885 | 0.708 | 0.008s |
| docling | 0.882 | 0.887 | 0.762s |
| marker | 0.861 | 0.808 | 53.932s |
| mineru | 0.831 | 0.873 | 5.962s |

## 功能特性

- ✅ **文本提取** - 正确阅读顺序，多列布局（XY-Cut++ 算法）
- ✅ **表格提取** - 简单/复杂/无边框表格，合并单元格
- ✅ **图片提取** - 带坐标、支持 Base64 或外部文件
- ✅ **OCR** - 80+ 语言，300 DPI+ 扫描件
- ✅ **公式** - LaTeX 格式输出
- ✅ **图表描述** - AI 生成图表/图片的文字描述
- ✅ **标题层级** - 自动检测 H1~H6
- ✅ **列表** - 编号、项目符号、嵌套列表
- ✅ **Tagged PDF** - 自动生成无障碍标签
- ✅ **AI 安全** - 自动检测隐藏文本、提示注入攻击

## 常见模式

### 批量处理 PDF 文件夹
```python
import opendataloader_pdf
import glob

pdf_files = glob.glob("docs/*.pdf")

opendataloader_pdf.convert(
    input_path=pdf_files,
    output_dir="output/",
    format="markdown,json"
)
```

### 提取表格到 CSV
```python
import json

result = opendataloader_pdf.convert(
    input_path="document.pdf",
    output_dir="output/",
    format="json"
)

# 从 JSON 中提取表格并转换为 CSV
import pandas as pd

for page in result["pages"]:
    for element in page["elements"]:
        if element["type"] == "table":
            df = pd.DataFrame(element["rows"])
            df.to_csv(f"table_page_{page['page_number']}.csv", index=False)
```

### 与向量数据库结合（RAG）
```python
from langchain_community.document_loaders import OpenDataLoaderPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.vectorstores import Chroma

# 加载 PDF
loader = OpenDataLoaderPDFLoader("document.pdf")
docs = loader.load()

# 分割文本
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)
chunks = text_splitter.split_documents(docs)

# 存入向量数据库
vectorstore = Chroma.from_documents(chunks, embedding_model)
```

## 故障排除

### "opendataloader-pdf not found"
```bash
pip install -U opendataloader-pdf
```

### 混合模式后端启动失败
```bash
# 检查端口是否被占用
lsof -i :5002
# 或更换端口
opendataloader-pdf-hybrid --port 5003
```

### OCR 中文识别失败
```bash
# 安装中文语言包
pip install -U "opendataloader-pdf[ocr-langs]"
```

## 参考链接

- [官方文档](https://www.opendataloader.org/docs)
- [GitHub 仓库](https://github.com/opendataloader-project/opendataloader-pdf)
- [中文文档](https://github.com/bbylw/opendataloader-pdf-cn)
- [LangChain 集成](https://python.langchain.com/docs/integrations/document_loaders/opendataloader_pdf/)

## 协议

Apache 2.0 - 可自由商用
