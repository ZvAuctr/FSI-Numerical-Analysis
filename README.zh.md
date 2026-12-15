# 流固耦合数值分析 · 第九轮私有研究存档

本次冻结四个阶段、六个研究周期。版本 1.0 对应 Git 附注标签 **round9-freeze-v1.0**。此次仅进行整理和完整性校验，研究结论沿用原稿。

## 阅读顺序

1. [中文综合报告](phases/phase4/Summary.zh.md)与[两篇论文阅读说明](phases/phase4/Papers.zh.md)。
2. [Paper A](papers/Paper-A/README.md) 研究显式 Robin–Neumann 格式在临界安全余量下的稳定性与固定初值收敛。[Paper B](papers/Paper-B/README.md) 研究非匹配周期三角网格的求积误差、精确抵消与压边约定。
3. [证明](proofs/README.md)、[实验程序与日志](experiments/README.md)、[精确算术证书](certificates/README.md)、[审查及剩余问题](reviews/README.md)、[文献与查新](references/README.md)。
4. [研究过程与时间依据](RESEARCH_STATUS.md)、[AI 使用说明](AI_DISCLOSURE.md)。

## 冻结与复核

[四份原始压缩包及历史校验记录](archive/)保持原样。[分阶段目录](phases/)收录全部 60 个原始成员，专题目录只作导航。每个阶段原有的文件清单也在对应目录中保留。

[总清单](MANIFEST.tsv)逐项标明相对路径、用途、来源、字节数与摘要。清单不列自身和外层校验文件。[总校验文件](SHA256SUMS.txt)覆盖清单及其列出的全部文件。检出冻结标签后，在仓库根目录运行下列命令。

    sha256sum --check SHA256SUMS.txt

本项目仍处于私有审查阶段。未确定公开方式、作者身份或开放许可，未确认学术优先权。历史时间记录不构成发表或优先权证明。
