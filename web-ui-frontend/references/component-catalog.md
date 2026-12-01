# 组件来源与选型

| 来源 | 适合场景 | 接入依据 |
| --- | --- | --- |
| [BoardUI](https://www.boardui.com/getting-started) | 数据密集的仪表盘、表格、图表、侧栏和代理状态 | React + Tailwind CSS v4。本地说明不随仓库分发，按 [获取说明](upstream/boardui/FETCH.md) 拉取后读 `UPSTREAM.md` 与 `references/components.md`。先核对项目主题，再用现有包管理器调用官方 CLI 添加具体组件。Pro 内容按已有授权使用。 |
| [Bencho](https://bencho.dev/) | 按键反馈、输入与文案的微交互、局部动效 | 从官网具体组件示例选择，核对源码获取方式、依赖及许可后接入项目。 |
| [HeroUI](https://heroui.com/en/docs/react/getting-started/agent-skills) | 表单、弹窗、菜单等需要一致交互与无障碍基础的 React UI | 先确认项目主版本。[本地 v3 说明](upstream/heroui-react/UPSTREAM.md) 适配 React 19、Tailwind v4 与 React Aria。现有 v2 项目查对应版本文档。 |
| [beUI Pro](https://pro.beui.dev/components/agents) | 发布页首屏、定价、社证和 CTA 等成组动效区块 | [本地 Pro 说明](upstream/beui-pro/UPSTREAM.md) 包含已授权注册表接入。付费内容需要现有授权。免费组件另查 [beUI 本地说明](upstream/beui/UPSTREAM.md)。 |
| [Libraries.dev](https://libraries.dev/skill) | 真实的思考、流式等待、语音、头像或图片生成状态 | 按具体效果读 [本地说明](upstream/libraries-dev/UPSTREAM.md) 中对应的参考，再安装单个所需包。 |
| [Watermelon UI](https://ui.watermelon.sh/installation) | 项目需要可复制和修改的 shadcn 风格 React 动效组件或区块 | 在已兼容的项目里使用组件页指定的 shadcn registry 项。加入前检查依赖、主题和目标文件冲突。 |

先按页面任务选组件，再决定是否需要动效。优先用一个主组件体系，接入局部组件时复用现有 token、布局和交互约定。

## 本地参考版本

- [Anthropic Frontend Design](https://github.com/anthropics/skills/tree/ca45fc496a3436251f191354091d557da31c15b5/skills/frontend-design)
- [BoardUI 官方注册表快照](https://www.boardui.com/r/skill.json) SHA-256 `d193a863bfcc67a3fed01c09424ee9e57f59e19fdb0044c8f46d12c943db590f`
- [HeroUI React v3](https://github.com/heroui-inc/heroui/tree/b2c65a5b5236550526f23d475b1ad0c6e5eab1a2/skills/heroui-react)
- [beUI 与 beUI Pro](https://github.com/starc007/ui-components/tree/4951ec85c02e28a9478dceb8994a8afa79cbacfe/skills)
- [UI/UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/902bf616a0cc590d3f89f233f0c4e00072e549f0/.claude/skills/ui-ux-pro-max)（MIT，仅核心检索技能；banner/brand/logo 等子技能未装）
- [Impeccable](https://github.com/pbakaus/impeccable/tree/b49177d32788f2dc585c42831d845dacf1ebed2c/.claude/skills/impeccable)（Apache-2.0，仅 reference 手册）
- [Hallmark](https://github.com/Nutlope/hallmark/tree/04977e15f3dfd6ee4b74c887dac3eb52665d6c92/skills/hallmark)（MIT，规则、主题说明与 sloplint）
- [Emil Kowalski Skills](https://github.com/emilkowalski/skill/tree/cdc447ac47ade70daa931b5134a56f9ba0b26e95)（MIT，15 篇 Web 动效与交互手册）
- [Awesome DESIGN.md](https://github.com/VoltAgent/awesome-design-md/tree/fcc70284932276d085f01ef9f83edde90b1258cb)（MIT，84 个品牌 DESIGN.md）
- 未收录：Taste Skill（与上两者高度重叠，且自带 Stop 钩子会在每轮结束跑浏览器检查）、Open Design（完整设计应用和付费模型平台，不是 skill）
- [Libraries.dev](https://github.com/Jakubantalik/Libraries.dev/tree/9a42e88847dab0ac145733f15cf90535e9cb59ab/skills/libraries-dev)

BoardUI 免费与 Pro 组件分别适用官方许可。详见 [BoardUI 许可说明](https://www.boardui.com/license)。

## 参考与灵感来源（未入库，用前核对许可和获取方式）

| 来源 | 用途 |
| --- | --- |
| DesignBookmark（网址待核实） | 动效 UI 预览，可复制 Claude/Codex 实现提示词；用来把「想要的动效」说清楚 |
| [Rare UI](https://rareui.com) | 稀有动画组件，单文件，支持 shadcn CLI |
| [goopUI](https://goop.timmcmasters.work/docs/components) | 液体滴落、拉伸、融合效果 |
| [Looseleaf](https://kevintngo.github.io/looseleaf/) / [Sketchbook UI](https://sarthakrawat-1.github.io/sketchbook-ui/) | 纸张、手绘笔记本风格 |
| [AffectUI](https://affectui.com) | AI 产品 / agent 可观测性界面（如多 agent 任务看板） |
| [ExpoKit](https://expokit.in) | React Native 移动端高端组件（付费为主） |
