from pathlib import Path

from grad_ppt import cli


def test_cli_uses_default_config(monkeypatch, tmp_path: Path):
    calls = {}

    def fake_create_presentation(config, output):
        calls["config"] = config
        calls["output"] = output
        return output

    monkeypatch.setattr(cli, "create_presentation", fake_create_presentation)

    exit_code = cli.main(["-o", str(tmp_path / "report.pptx")])

    assert exit_code == 0
    assert calls["config"].title == "研究生组会汇报"
    assert calls["output"] == tmp_path / "report.pptx"
