#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
化工 PID 识图辅助脚本：将 PDF 图纸逐页渲染为 PNG 图像，便于后续视觉识别。

用法：
    python render_pdf.py <input.pdf> [-o <output_dir>] [-d <dpi>]

参数：
    input.pdf    输入的 PID PDF 文件路径
    -o, --output 输出目录（默认与输入文件同名目录）
    -d, --dpi    渲染分辨率（默认 220，约 2.2 倍 PDF 默认 72 dpi）

输出：
    output_dir/page_01.png, page_02.png, ...
"""
import argparse
import os
import sys


def render_pdf(input_path: str, output_dir: str, dpi: int = 220):
    try:
        import pymupdf
    except ImportError as exc:
        sys.stderr.write(
            "缺少 pymupdf。请先安装：pip install pymupdf\n"
        )
        raise exc

    if not os.path.isfile(input_path):
        raise FileNotFoundError(f"找不到输入文件：{input_path}")

    os.makedirs(output_dir, exist_ok=True)

    doc = pymupdf.open(input_path)
    scale = dpi / 72.0
    matrix = pymupdf.Matrix(scale, scale)

    generated = []
    for i, page in enumerate(doc, start=1):
        pix = page.get_pixmap(matrix=matrix)
        out_name = f"page_{i:02d}.png"
        out_path = os.path.join(output_dir, out_name)
        pix.save(out_path)
        generated.append(out_path)
        print(f"已生成：{out_path}  ({pix.width}x{pix.height})")

    doc.close()
    return generated


def main():
    parser = argparse.ArgumentParser(description="将 PID PDF 渲染为 PNG 图像")
    parser.add_argument("pdf", help="输入 PDF 文件路径")
    parser.add_argument(
        "-o",
        "--output",
        help="输出目录（默认：<pdf 文件名>_pages）",
    )
    parser.add_argument(
        "-d",
        "--dpi",
        type=int,
        default=220,
        help="渲染 DPI（默认 220）",
    )
    args = parser.parse_args()

    input_path = os.path.abspath(args.pdf)
    if args.output:
        output_dir = os.path.abspath(args.output)
    else:
        base, _ = os.path.splitext(input_path)
        output_dir = base + "_pages"

    generated = render_pdf(input_path, output_dir, args.dpi)
    print(f"\n共生成 {len(generated)} 页图像，保存在：{output_dir}")


if __name__ == "__main__":
    main()
