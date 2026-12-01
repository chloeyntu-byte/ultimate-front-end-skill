---
name: web-ui-frontend
description: 设计、搭建、重做或评审网页和应用 UI，适用于产品页、仪表盘、交互界面、前端视觉升级，以及「看起来像 AI 做的/太普通/不够精致」时的设计评审与打磨。用 Anthropic Frontend Design 定方向，Impeccable、Hallmark、UI/UX Pro Max 做评审与底线检查，Emil Kowalski 手册管动效与交互手感，Awesome DESIGN.md 提供 84 个品牌风格起点，并按项目选用 BoardUI、Bencho、HeroUI、beUI、Libraries.dev 或 Watermelon UI。
---

# 网页与 UI 前端

1. 查看真实内容、主任务、页面状态和现有框架、组件库、主题及包管理器。明确页面第一眼要传达什么，以及用户接下来要完成什么。
2. 写代码前定一个能落实的视觉方向，包括字型与层级、色彩角色、布局密度、关键动效和一个能体现产品特征的画面。让标题、图像和布局服从内容。缺少方向时，从产品、用户与品牌提炼，参考 [Anthropic Frontend Design](references/upstream/frontend-design/UPSTREAM.md)。需要具体的风格、配色、字体搭配候选时，用 [UI/UX Pro Max](references/upstream/ui-ux-pro-max/UPSTREAM.md) 的本地检索：`python3 references/upstream/ui-ux-pro-max/scripts/search.py "<产品 行业 关键词>" --design-system`（或 `--domain style|color|typography|ux`，纯标准库，路径以本技能目录为准）。结果只作候选，最终方向仍由内容和品牌决定。
3. 先用现有组件和设计 token。只有现有实现无法满足需求时，才按 [组件来源与选型](references/component-catalog.md) 选具体组件，确认版本、许可证、样式依赖和要写入的文件。组件安装落在实际项目，沿用它的包管理器。原始说明里的全局安装和 MCP 配置命令用于参考，项目使用组件本身不需要执行这些命令。
4. 用实际内容和状态完成实现。检查窄屏、长文案、键盘和焦点、对比度、减少动态效果设置，以及加载、空态和错误。运行项目已有的检查，并对照 UI/UX Pro Max 的 `references/pro-rules.md` 交付前清单。静态 HTML/CSS 可加跑 Hallmark 的反 AI 模板检查：`node references/upstream/hallmark/scripts/sloplint.mjs <文件或目录>`（纯 Node；`--render` 另需 puppeteer-core 与 Chromium）。能开页面时在桌面与窄屏各检查一次主流程。
5. 要公开发布的静态站或开源前端，发布前按 [公开发布检查清单](references/public-release-checklist.md) 逐条核对：可复现构建、脱敏扫描及扫描器自测、文案口径、Playwright 几何与本地化断言。

视觉取舍以用户给定的设计系统为准。配色、字体、分隔线和动效各有具体功能。为等待状态加入动效时保留清晰的文字状态，尊重减少动态效果设置。

架构图、流程图、时序图、甘特图等独立图表如果装了专门的图表技能（例如 `diagram-design`）就交给它，配色沿用本项目 token。

## 评审与打磨（反「AI 模板感」）

- 用户说「看起来像 AI 做的、太普通、太花、不够精致」，或交付前要做设计评审时，按 [Impeccable](references/upstream/impeccable/UPSTREAM.md) 的对应手册执行：评审读 `reference/critique.md`（打分见 `critique-rubric.md`）与 `audit.md`；改得更大胆或更克制读 `bolder.md` / `quieter.md`；精简读 `distill.md`；收尾读 `polish.md`；改动效读 `animate.md`；改字体排版读 `typeset.md`。任何 UI 修改前先读 `reference/craft-floor.md`。只用手册，不调用它的 `scripts/impeccable` 启动器（未安装）。
- 新做页面时，可参考 [Hallmark](references/upstream/hallmark/UPSTREAM.md) 的「The Floor」底线和 `references/gates.md` 的反射性默认项，以及 `references/themes/` 的 50 套主题说明；不走它的发主题、提问流程。
- 优先级：用户当次要求 > 项目已有设计系统（DESIGN.md、主题 token 与组件规范等）> Anthropic Frontend Design 定方向 > Impeccable / Hallmark / UI/UX Pro Max 的通用规则。Hallmark 中偏个人口味的条目（不用 eyebrow、不用字距大写标签、约 80 字一屏等）只作提醒，与已定风格冲突时不改。

## 动效与交互手感（Emil Kowalski）

手册在 `references/upstream/emil-kowalski/<名称>/GUIDE.md`，按任务挑一篇读：
- 新做动画 `animate`；多个元素一起动（错峰列表、首屏入场）`choreograph`；拖拽/滑动/抽屉 `gestures`。
- 评审已有动效 `review-animations`；删掉多余动效 `remove-animations`；整站动效审计出计划 `improve-animations`；找该加动效的地方 `find-animation-opportunities`；掉帧 `animation-performance`。
- 用户描述说不清的效果，用 `animation-vocabulary` 对上术语；组件细节打磨 `emil-design-eng`；苹果式弹簧与材质 `apple-design`；手机上像原生 `mobile-native`。
- 用极端数据压测界面（超长名、空、海量、非拉丁文）`break-ui`；选库 `pick-ui-library`；把本次的设计修改意见沉淀成规则 `learn-taste`（写进项目 DESIGN.md）。
- 速查：`ui-cheatsheet.md`、`performance-cheatsheet.md`。

## 借品牌风格（Awesome DESIGN.md）

`references/upstream/awesome-design-md/<品牌>.md` 收了 84 个知名产品官网的设计 token（色板、字体、字号、间距、圆角），如 linear.app、vercel、stripe、apple、nvidia、figma、notion、x.ai。用户说“做成像 X 那样”或要一个现成的成熟方向时，读对应文件作为起点，再换成项目自己的字体、品牌色和内容。不照搬品牌 logo、专有字体和标志性构图；已有成熟设计系统的项目不用它。
