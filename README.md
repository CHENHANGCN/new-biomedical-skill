# 六专家生物医学综述工作室 (`biomedical-review-studio`)

独立部署于 `D:\antigraty\plugins\biomedical-review-studio` 的生物医学叙述性综述写作、科学编辑与模拟同行评审插件（自 `.codex/skills/biomedical-review-studio` 无损迁移，与原 `.codex` 目录完全独立）。

## 核心能力

- **领域深研（v1.1 新增）**：以用户材料为种子主动检索（PubMed / Europe PMC / OpenAlex / ClinicalTrials.gov），做引文滚雪球与专门的反证检索，分层精读全文并写研究卡片，必要时用子代理并行深读，形成证据链、冲突矩阵与领域研读简报。
- **研究设计评估工具箱（v1.1 新增）**：RCT、观察性研究、孟德尔随机化、预测模型、动物模型、类器官、组学、CRISPR 筛选等设计的核查要点与证据层级阶梯。
- **写作内功（v1.1 新增）**：把 140 篇综述学习库提炼成 14 个可直接使用的写作动作和深度自检表，写作时不再与学习库逐篇比对。
- **选题与论证设计**：明确核心科学问题、读者定位、最接近综述差异及章节论证主轴。
- **起草、深度改写与科学编辑润色**：建立承重证据台账与跨研究材料关系，分离核查工作记录与可发表正文，执行独立局部核对与正文验收清单。
- **四角色隔离模拟审稿（R1–R4）**：创新与期刊适配（R1）、证据与方法（R2）、机制与转化（R3）、论证与表达（R4）对同一冻结稿独立盲审并汇总问题矩阵。
- **按审稿意见实质修订与复核**：区分实质科学/结构修改与语言润色，保留稳定意见编号并逐条追踪“已验收 / 待复核 / 待资料 / 保留异议”状态。
- **参考文献真实性与撤稿状态核验**：按身份核验、支持核验与状态核验三层标准审计引文，附离线一致性校验脚本 `scripts/check_ledger.py`。

## 调用与维护位置

- **快捷调用**：在聊天输入框输入 `/biomedical-review-studio` 或直接用自然语言描述综述任务即可触发。
- **实体文件目录**：`D:\antigraty\plugins\biomedical-review-studio\skills\biomedical-review-studio\`
- **注册配置**：通过全局 `C:\Users\13250\.gemini\config\plugins.json` 直接指向 `D:/antigraty/plugins`（实体文件100%位于 D 盘，不占用 C 盘空间，支持在 Antigravity Customizations 界面随时启用或停用）。
