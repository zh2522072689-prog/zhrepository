"""Command line interface for the graduate group meeting PPT generator."""

from __future__ import annotations

import argparse
from pathlib import Path

from .generator import create_presentation
from .model import build_default_config, load_config


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="grad-ppt",
        description="根据 JSON/YAML 配置自动生成研究生组会汇报 PPT。",
    )
    parser.add_argument(
        "-c",
        "--config",
        type=Path,
        help="汇报内容配置文件（支持 .json/.yaml/.yml）。不提供时使用默认组会模板。",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=Path("group_meeting_report.pptx"),
        help="输出 PPTX 文件路径，默认：group_meeting_report.pptx。",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    config = load_config(args.config) if args.config else build_default_config()
    output = create_presentation(config, args.output)
    print(f"已生成：{output}")
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
