#!/usr/bin/env python3
"""
OpenDataLoader PDF 批量转换脚本
支持单文件、多文件、文件夹批量处理
"""

import argparse
import sys
import os
import glob
from pathlib import Path


def batch_convert(input_paths, output_dir, format="markdown,json", hybrid=False):
    """批量转换 PDF 文件"""
    try:
        import opendataloader_pdf
    except ImportError:
        print("错误: opendataloader-pdf 未安装。请先运行: pip install -U opendataloader-pdf")
        sys.exit(1)

    # 收集所有 PDF 文件
    pdf_files = []
    for path in input_paths:
        if os.path.isdir(path):
            pdf_files.extend(glob.glob(os.path.join(path, "*.pdf")))
        elif path.endswith('.pdf') and os.path.exists(path):
            pdf_files.append(path)

    if not pdf_files:
        print("错误: 未找到 PDF 文件")
        sys.exit(1)

    print(f"找到 {len(pdf_files)} 个 PDF 文件，开始转换...")

    # 确保输出目录存在
    os.makedirs(output_dir, exist_ok=True)

    # 批量转换
    kwargs = {
        "input_path": pdf_files,
        "output_dir": output_dir,
        "format": format
    }
    if hybrid:
        kwargs["hybrid_mode"] = "hybrid"

    try:
        result = opendataloader_pdf.convert(**kwargs)
        print(f"✓ 转换完成！输出目录: {output_dir}")
        return result
    except Exception as e:
        print(f"✗ 转换失败: {e}")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="OpenDataLoader PDF 批量转换工具",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  %(prog)s file.pdf -o output/                    # 转换单个文件
  %(prog)s docs/*.pdf -o output/                  # 转换多个文件
  %(prog)s ./docs/ -o output/ -f markdown         # 转换文件夹，仅输出 Markdown
  %(prog)s file.pdf -o output/ --hybrid           # 使用混合模式（复杂文档）
        """
    )
    parser.add_argument("inputs", nargs="+", help="输入 PDF 文件或文件夹")
    parser.add_argument("-o", "--output", default="output/", help="输出目录 (默认: output/)")
    parser.add_argument("-f", "--format", default="markdown,json", help="输出格式 (默认: markdown,json)")
    parser.add_argument("--hybrid", action="store_true", help="使用混合模式（需要 opendataloader-pdf[hybrid]）")

    args = parser.parse_args()

    batch_convert(args.inputs, args.output, args.format, args.hybrid)


if __name__ == "__main__":
    main()
