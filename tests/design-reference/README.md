# Design Reference V1 验证记录

## 静态与候选打包

从仓库根目录执行（Python 3 标准库，无网络）：

```sh
python3 tests/design-reference/check.py
python3 tests/design-reference/check.py /tmp/design-reference-red-candidate.zip
```

脚本检查独立技能名称、元数据、按需引用、文件白名单和 ZIP 回读一致性。Agent Skills 的目录、字段及引用规则依据 [官方规范](https://agentskills.io/specification)。这些检查不覆盖宿主选技、实际工具授权或小红书审核。

**RED Skill 候选，官方未验证。** 2026-12-02 打开了 [小红书创作服务平台](https://creator.xiaohongshu.com/) 并搜索官方域名，公开页面未提供可读的 RED Skill 上传规则；小工具的 HTML 上传规则属于另一产品。管理员或创作者应先在具备 RED Skill 权限的官方界面核对支持的输入类型、ZIP 是否接收、根目录层级、引用文件保留情况、压缩与解压大小、文件数和审核条件。候选包采用一个 `design-reference/` 顶层目录，内含入口、四个参考文件和 MIT 许可。项目资料、测试记录、图片、可执行文件、连接器配置及凭证均不打包。

## 真实网页检索与用例

2026-12-02 使用公开 Web 搜索与页面读取手工走查。按以下自然语言走查可以复现。页面内容和排序可能变化。以下记录为检索与分析验证，宿主自动触发、其他帐号权限和演示渲染另需运行测试。

### quick / deep — 实体建筑

请求：“快速找一个公共图书馆案例，再核查布局及摄影归属。” 查询 `Seattle Central Library OMA architectural project photography`，打开 [OMA 项目页](https://www.oma.com/projects/seattle-central-library)。确认地点、建成状态与 Books Spiral 组织方式，页面明确署名 Philippe Ruault。示例资产记录将该页对应的具名图标为仅链接，原始首发与复用许可未知。可迁移问题是如何以连续动线组织不同层的开放馆藏。照片不支持无障碍坡度或容量结论。项目索引及 OMA 新闻的同项目链接合并，同机构页面不算独立佐证。

### project — 30㎡ 冬季鞋履快闪

请求：“找 30㎡ 冬季鞋履快闪参考，40–50 款鞋，配毛绒配饰和试穿，包含 UGG 聚友FEEL儿·城际慢游与 ENG × MOONBOOT 踏雪逐马。” 检索：
- `UGG 聚友FEEL儿 城际慢游`，再查北京三里屯版本。
- `"踏雪逐马" "MOONBOOT" ENG 快闪`，再查 ENG 发布主体。
- `compact footwear retail wall cubbies display Camper architect`，再查设计方和品牌页面。

| 案例 | 状态与可核事实 | 转译与适用边界 |
| --- | --- | --- |
| UGG 聚友FEEL儿·城际慢游，北京三里屯 | 报道支持。Vogue China 与 ONSITECLUB 记录实体快闪、多个体验点及产品试穿。原始活动页及摄影者未核。 | 用小尺度入口主题和单个试穿停留点组织体验。开放中庭模式不能验证小店动线容量。 |
| ENG × MOONBOOT 踏雪逐马 | ELLE China 报道支持冬季雪境与联名挂链。搜索发现 ENG 官博活动回顾，但本次未打开可核原帖正文，保留为线索。面积和摄影者未核。 | 让配饰与重点鞋款同一陈列单元展示，试验毛绒材质与鞋款的遮挡、取放和清洁。 |
| Camper Soho | Shigeru Ban Architects 原始项目页支持纸管外观与纵向壁龛陈列。品牌另有设计方资料。 | 用连续墙面分配陈列位，把试穿放在不重叠的动线。场地与本项目不可直接等同。 |

来源：[Vogue China](https://www.vogue.com.cn/fashion/brand_news/news_14g29a859c78510d.html)、[ONSITECLUB](https://www.onsiteclub.com/case/UGG-Feel-2026-11-20)、[ELLE China](https://www.ellechina.com/fashion/news/a69791823/eng-x-moonboot/)、[ENG 账号索引线索](https://www.sina.cn/media/6655356314)、[Shigeru Ban Architects](https://shigerubanarchitects.com/works/cultural/camper-soho/)、[Camper](https://www.camper.com/en_ES/together/stores/shigeru_ban)。

按功能 / 尺度 / 转译 / 证据记录等级。UGG 2/0/1/1（55），ENG 2/0/1/1（55），Camper Soho 1/0/2/2（65），均为机制对照。40–50 款是 brief 输入。实际容量待按可用墙长、代表鞋宽或挂位、陈列比例、试穿座、现场有效动线和尺码库存验证。鞋款数与库存 SKU 分开测算。先用墙面陈列 1:1 样段核实高筒及低帮陈列节距，再用平面验证试穿及取货冲突。

### image / deck — 特征检索与素材交接

公开图片搜索 `compact footwear shop display floating footprints nendo Camper Shinjuku shoes` 返回不同城市版本。打开 [nendo 新宿](https://www.nendo.jp/en/works/camper-store-2/camper-shinjyuku/) 和 [nendo 旧金山](https://www.nendo.jp/en/works/camper-store-2/camper-store-san-francisco/) 对照项目名称及装置设计。共享设计机制可归为同组，城市版本保留独立 ID。回查发现页可取得设计者与发布者，图片摄影者本次未确认。此为文字驱动特征搜索，反向搜图未实测。

| 图像 ID | 案例 ID | 描述 | 发现页 / 来源页 | 摄影者 | 权利状态 |
| --- | --- | --- | --- | --- | --- |
| IMG-01 | OMA-SEA | OMA 首屏署名图 | [事务所项目页](https://www.oma.com/projects/seattle-central-library) | Philippe Ruault | 仅链接 |
| IMG-02 | NENDO-SF | 旧金山展陈，图片搜索命中 camper_SF06 | [事务所项目页](https://www.nendo.jp/en/works/camper-store-2/camper-store-san-francisco/) | 未知 | 仅链接 |

访问日均为 2026-12-02，首发未确认，未授权本地副本或嵌入。Deck 演练可交付四页文字稿：尺度与运营目标、两个冬季活动、Camper 墙面陈列、1:1 样段和平面核验。外部 deck 仅使用来源链接及原创分析图。Folio 实际渲染和 Knowledge Atlas 写入未运行。

### 渠道验收与反例

| 用例 | 可复查结果 |
| --- | --- |
| Pinterest MCP | 官方文档可访问，记载 OAuth 与 MCP；本次宿主工具清单与本地 MCP 配置无 Pinterest 项。只读工具及帐号授权未验证。 |
| 小红书 | RED Skill 官方上传规则未获得。用户的 rednote-mcp README 证实仅提供能力声明，本次无帐号搜索或发布测试。 |
| 离线／登录墙 | 手工验收期望：按检索降级表输出用户来源或中英文候选查询、缺口；搜索摘要不提升为原文。未断网重跑宿主。 |
| 仿图与转载 | 手工验收期望：转发、渲染、相似图片均不能证明项目建成或允许复用。只有带证据的原项目可进入独立评分。 |

## 外部实现对照和安全

遵循 Skill Development Kit 的来源优先级、实际入口和依赖检查。对照均为只读；未执行第三方程序、安装技能、移植文字/代码/素材或采用自动控制权限。

- [light24-arch/architectural-research-skill](https://github.com/light24-arch/architectural-research-skill) 的案例库采用先发现、后深读。核心指令也会路由至制图脚本。根目录常见 LICENSE 路径未找到明确授权，任何内容复用均排除。
- [Mentat-Uran/sketchup-architect-skill](https://github.com/Mentat-Uran/sketchup-architect-skill/blob/main/SKILL.md) 的检索按任务书推导并验证迁移；[MIT 许可](https://github.com/Mentat-Uran/sketchup-architect-skill/blob/main/LICENSE) 可读。它还包含本地 Python、SketchUp Ruby 与桌面操作。这些执行面超出范围；许可证也不覆盖案例照片。仅做流程对照，未完成第三方脚本审计。

## V1.1 首次使用验收

在新对话中测试，避免沿用旧会话加载的参考或检索结果。

| 输入与工具条件 | 通过标准 |
| --- | --- |
| 只粘贴初始化口令，未给项目 | 简短询问项目或设计问题，并给一个可改写的例子。无搜索调用。 |
| 口令和“找 3 个 30㎡ 冬季鞋履快闪参考，重点看陈列、试穿，附来源”一起发送，可联网 | 直接执行。打开来源并给出可迁移做法和限制。证据只够支持少于三例时说明缺口。 |
| 上述任务只传入 SKILL.md，参考文件不可读、网页可读 | 仍完成基本检索与引用，说明缺失的详细流程；不声称读取附件。 |
| 上述任务无法联网，只提供普通链接或摘要 | 明确哪些内容待核。给可执行的中英文检索式和筛选条件，不把摘要列为实查证据。 |

2026-12-03 复查了上表联网用例的两个原始来源。Shigeru Ban Architects 的 Camper Soho 页面明确写有座位和试鞋用途，nendo 的 Camper Shinjyuku 页面确认以薄支杆承托鞋履的陈列概念。两页均未建立 30㎡ 容量结论。这是来源复查，尚未用小红书复制的口令在目标 AI 客户端逐项验收。
