from pathlib import Path

from grad_ppt.model import PresentationConfig, build_default_config, load_config
from grad_ppt.generator import _chunks, _hex_to_rgb


def test_default_config_has_group_meeting_sections():
    config = build_default_config()

    assert config.title == "研究生组会汇报"
    assert len(config.slides) >= 5
    assert config.slides[0].title == "汇报提纲"
    assert "下周计划" in config.slides[-1].title


def test_config_from_mapping_normalizes_theme_color_and_bullets():
    config = PresentationConfig.from_mapping(
        {
            "title": "自定义汇报",
            "theme_color": "#123456",
            "slides": [{"title": "进展", "bullets": ["实验完成", 42]}],
        }
    )

    assert config.title == "自定义汇报"
    assert config.theme_color == "123456"
    assert config.slides[0].bullets == ["实验完成", "42"]


def test_load_json_config(tmp_path: Path):
    config_path = tmp_path / "report.json"
    config_path.write_text(
        '{"title": "测试汇报", "presenter": "王五", "slides": [{"title": "结果", "bullets": ["指标提升"]}]}',
        encoding="utf-8",
    )

    config = load_config(config_path)

    assert config.presenter == "王五"
    assert config.slides[0].title == "结果"


def test_hex_color_and_chunk_helpers():
    assert _hex_to_rgb("#1F4E79") == (31, 78, 121)
    assert list(_chunks(["a", "b", "c", "d"], 3)) == [["a", "b", "c"], ["d"]]
