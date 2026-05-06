"""Data model and configuration loading for graduate group meeting slides."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
import json
from pathlib import Path
from typing import Any, Mapping

DEFAULT_SECTIONS = [
    "本周研究进展",
    "关键实验 / 仿真结果",
    "文献阅读与启发",
    "遇到的问题与讨论",
    "下周计划",
]


@dataclass
class SlideSpec:
    """A single slide in the generated presentation."""

    title: str
    bullets: list[str] = field(default_factory=list)
    speaker_notes: str = ""


@dataclass
class PresentationConfig:
    """User-editable content used to render a group meeting PowerPoint."""

    title: str = "研究生组会汇报"
    presenter: str = "汇报人"
    advisor: str = "导师"
    group: str = "课题组"
    date: str = field(default_factory=lambda: date.today().isoformat())
    project: str = "研究课题"
    theme_color: str = "1F4E79"
    slides: list[SlideSpec] = field(default_factory=list)

    @classmethod
    def from_mapping(cls, data: Mapping[str, Any]) -> "PresentationConfig":
        slides = [
            SlideSpec(
                title=str(item.get("title", "未命名页面")),
                bullets=[str(bullet) for bullet in item.get("bullets", [])],
                speaker_notes=str(item.get("speaker_notes", "")),
            )
            for item in data.get("slides", [])
        ]
        return cls(
            title=str(data.get("title", cls.title)),
            presenter=str(data.get("presenter", cls.presenter)),
            advisor=str(data.get("advisor", cls.advisor)),
            group=str(data.get("group", cls.group)),
            date=str(data.get("date", date.today().isoformat())),
            project=str(data.get("project", cls.project)),
            theme_color=str(data.get("theme_color", cls.theme_color)).lstrip("#"),
            slides=slides,
        )


def build_default_config() -> PresentationConfig:
    """Return a practical default outline for weekly graduate seminars."""

    slides = [
        SlideSpec(
            title="汇报提纲",
            bullets=DEFAULT_SECTIONS,
        ),
        SlideSpec(
            title="本周研究进展",
            bullets=[
                "完成的实验、推导、代码或数据处理工作",
                "与上周计划的对应关系：完成 / 部分完成 / 调整原因",
                "可量化产出：样本数、指标提升、运行耗时、论文页数等",
            ],
        ),
        SlideSpec(
            title="关键实验 / 仿真结果",
            bullets=[
                "核心图表占位：建议替换为结果截图或曲线图",
                "主要结论：相较 baseline 的变化与原因分析",
                "可信度说明：重复次数、误差范围、消融设置",
            ],
        ),
        SlideSpec(
            title="文献阅读与启发",
            bullets=[
                "本周阅读文献：作者、年份、研究问题",
                "可借鉴的方法、评价指标或实验设计",
                "与本课题的关联：可以直接尝试的 1-2 个想法",
            ],
        ),
        SlideSpec(
            title="遇到的问题与讨论",
            bullets=[
                "当前卡点：理论、实验、工程或写作问题",
                "已尝试方案及失败原因",
                "希望老师和同学重点讨论的问题",
            ],
        ),
        SlideSpec(
            title="下周计划",
            bullets=[
                "优先级 1：最关键、可验证的任务",
                "优先级 2：补充实验 / 数据清洗 / 论文修改",
                "风险与备选方案：如果任务受阻，将如何调整",
            ],
        ),
    ]
    return PresentationConfig(slides=slides)


def load_config(path: Path) -> PresentationConfig:
    """Load JSON or YAML configuration from disk."""

    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".json":
        data = json.loads(text)
    else:
        try:
            import yaml
        except ImportError as exc:  # pragma: no cover - dependency hint
            raise RuntimeError("读取 YAML 需要安装 PyYAML：pip install PyYAML") from exc
        data = yaml.safe_load(text) or {}
    if not isinstance(data, Mapping):
        raise ValueError("配置文件顶层必须是对象 / 字典。")
    return PresentationConfig.from_mapping(data)
