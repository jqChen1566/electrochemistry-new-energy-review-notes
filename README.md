# 电化学与新能源学习资料

A4 图文学习资料，145 页。内容覆盖电化学基础、电池、燃料电池、氢能源四部分，并包含题库逐题详解、公式与符号索引、人名与名词双语索引、PPT 重点补遗及逐份覆盖核对。

## 下载

- [电化学与新能源学习资料.pdf](./电化学与新能源学习资料.pdf)

## 内容结构

| 部分 | 内容 |
|---|---|
| 第一部分 | 电化学体系与界面、电化学热力学、电极动力学、传质与电化学表征 |
| 第二部分 | 电池性能指标与测试、一次与二次电池、锂离子电池原理与材料、衰减安全与新型体系 |
| 第三部分 | 燃料电池概述与类型、热力学、动力学与极化、传质水热管理与系统 |
| 第四部分 | 氢的性质与制氢、储氢材料与热力学、氢能器件输运与安全 |
| 第五部分 | 题库逐题详解、公式与符号索引 |
| 附录 A--G | 公式总表、复习速查、覆盖矩阵、人名索引（中文—英文）、名词索引（中文—英文）、PPT 重点补遗、PPT 全内容补遗与覆盖核对 |

## 仓库内容

| 路径 | 说明 |
|---|---|
| `电化学与新能源学习资料.pdf` | 排版后的 A4 成品，145 页 |
| `latex/main.tex` | 全书总控文件 |
| `latex/preamble.tex` | 页面、字体、颜色、盒子与图表样式 |
| `latex/frontmatter.tex` | 封面、使用说明、知识地图、常数与符号表 |
| `latex/chapters/` | 第 1--17 章与附录 A--G 的 LaTeX 源码和全部 TikZ/PGFPlots 图件 |
| `scripts/check_coverage.py` | 章节文件、题库编号、标签与输入文件的覆盖检查 |

本仓库只包含自主编写的学习资料、LaTeX 源码与检查脚本。课程原始 PDF、教材扫描件、OCR 转换结果、图片提取物与中间分析文件均未包含。

## 编译

在 `latex/` 目录使用 XeLaTeX 连续编译两遍：

```bash
cd latex
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

需要 TeX Live 2025 或兼容版本，主要依赖 `ctex`、`tcolorbox`、`tikz`、`pgfplots`、`booktabs`、`tabularx`、`longtable`、`siunitx`、`mhchem`、`fancyhdr`、`tocloft`、`hyperref` 与 Fandol 中文字体。编译产物位于 `latex/main.pdf`。

## 覆盖检查

在仓库根目录运行：

```bash
python scripts/check_coverage.py
```

脚本检查：

- 第 1--17 章和附录 A--G 文件齐全；
- 题库编号 T01--T32 全部出现在第 16--17 章；
- `main.tex` 引用的文件存在；
- 章节标签与附录标签齐全；
- 无 `TODO`、`待补充`、`占位符` 等占位文本。

通过时输出 `COVERAGE_OK`。

## 说明

- 图件均由 TikZ/PGFPlots 重绘；函数曲线、示意曲线与典型范围均在正文或图注中注明适用条件。
- 正文涉及课程讲义的公式、例题与工程数据；原始讲义与教材文件未在仓库中分发。如需核对课程范围，请以任课教师提供的原始材料为准。
- 资料为个人学习整理，可能存在疏漏；欢迎通过 Issue 指出。

## 许可证

除另有说明外，本仓库中的原创文本、LaTeX 源码与图件采用 [CC BY-SA 4.0](LICENSE) 许可证。
