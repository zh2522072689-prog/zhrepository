# 研究生组会汇报 PPT 自动生成器

这个项目提供一个命令行程序 `grad-ppt`，可以根据 JSON 或 YAML 配置自动生成适合研究生组会汇报的 PowerPoint 文件。默认模板覆盖组会常见内容：研究进展、实验结果、文献阅读、问题讨论和下周计划。

## 安装

```bash
python -m pip install -e .
```

## 快速生成默认模板

```bash
grad-ppt -o group_meeting_report.pptx
```

## 使用自定义内容

先复制并修改示例配置：

```bash
cp examples/group_meeting.yaml my_report.yaml
```

然后生成 PPT：

```bash
grad-ppt -c my_report.yaml -o my_report.pptx
```

## 配置字段

| 字段 | 说明 |
| --- | --- |
| `title` | 封面标题 |
| `presenter` | 汇报人 |
| `advisor` | 指导老师 |
| `group` | 课题组或实验室名称 |
| `date` | 汇报日期 |
| `project` | 研究课题名称 |
| `theme_color` | 主题色，6 位十六进制 RGB，例如 `1F4E79` |
| `slides` | 正文页面列表，每页包含 `title`、`bullets` 和可选 `speaker_notes` |

## 示例配置

```yaml
title: "研究生组会汇报"
presenter: "张三"
advisor: "李老师"
group: "智能系统实验室"
date: "2026-05-06"
project: "面向多模态数据的鲁棒表示学习"
theme_color: "1F4E79"
slides:
  - title: "本周研究进展"
    bullets:
      - "完成数据清洗脚本，处理 12,000 条样本。"
      - "复现实验 baseline，验证集准确率达到 81.3%。"
```

## 开发与测试

```bash
python -m pytest
```
