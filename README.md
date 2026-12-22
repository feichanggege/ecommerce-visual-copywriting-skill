# 电商视觉策划与文案 Skill

把商品资料变成主图、详情页和跨境 Listing 的文案与画面方案。可以只改一个标题，也可以交付整套分镜和设计师执行卡。

**中文** · [English](README.en.md)　|　[快速安装](#30-秒上手) · [使用示例](#使用示例) · [支持平台](#支持平台) · [安全边界](#安全边界)

<p align="center"><img src="assets/hero.svg" width="100%" alt="电商视觉策划 Skill：输入商品资料，交付主图分镜、图内文案、生图 Prompt 和合规自检"></p>

<p align="center"><a href="https://github.com/feichanggege/ecommerce-visual-copywriting-skill/stargazers"><img src="https://img.shields.io/github/stars/feichanggege/ecommerce-visual-copywriting-skill?style=flat-square&label=Stars" alt="Stars"></a> <a href="https://github.com/feichanggege/ecommerce-visual-copywriting-skill/actions/workflows/verify.yml"><img src="https://github.com/feichanggege/ecommerce-visual-copywriting-skill/actions/workflows/verify.yml/badge.svg" alt="Verify"></a> <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-green?style=flat-square" alt="License"></a> <img src="https://img.shields.io/badge/支持-Claude%20Code%20%7C%20Codex%20%7C%20Claude.ai-blue?style=flat-square" alt="Works with"></p>

## 30 秒上手

1. 运行安装命令。

   ```bash
   npx skills add feichanggege/ecommerce-visual-copywriting-skill
   ```

2. 发商品图和资料，说明商品名或授权据图拟名，例如“这是厨房收纳架，帮我做一套淘宝主图”。
3. 选填或跳过偏好问卷。资料齐全时直接交付分镜、文案和生图 Prompt，缺关键证据时先确认分镜并一次列出缺口。

[手动安装](#手动安装)支持 Codex、Claude Code、插件市场和 Claude.ai 上传 ZIP。

## 它解决什么

| 常见情况 | 用了这个 Skill |
|---|---|
| 首图只有氛围句，看不出卖什么 | 首图先说清商品，卖点放第二层 |
| 五张图反复讲同一个卖点 | 按买家顾虑分工，整套去重 |
| “待补”“备注”印到了成品图上 | 缺口只列在稿外，交付前扫描 |
| 资质、销量、功效凭空冒出来 | 逐条记证据，没依据就不写 |

觉得有用，欢迎点个 Star；用得不顺手，[提个 Issue](https://github.com/feichanggege/ecommerce-visual-copywriting-skill/issues)。

## 首图先让人认出商品

> 帮我改淘宝第一张主图的标题。商品原名是“飘带裙摆项链”，只有款式图，没有材质证明。

<p align="center">
  <img src="assets/showcase-output.svg" width="640" alt="首图主标题改稿。将波浪贴着锁骨改为飘带裙摆项链，保留款式名并写清商品品类。">
</p>

**原稿**　波浪贴着锁骨

**改稿**　飘带裙摆项链

沿用已确认的名称。单看标题就能认出商品，没依据的材质和佩戴效果不写。右侧为装饰线稿，展示的是文案改动。[查看两个原名案例](examples/README.md#example-7首图先说商品保留原始名字)

## 使用示例

### 只要一句文案

> 淘宝厨房伸缩收纳架，已核实宽度可调。把第二张图的“解锁更多可能”改成一句具体的话，只给成品文案。

```text
按台面宽度调节
```

### 先看分镜

> 给厨房伸缩收纳架规划主图。原来的三张都在讲伸缩，帮我去重。已核对该款说明书和尺寸图，外宽可从 40 厘米调到 60 厘米。先出分镜，等我确认。

| 买家顾虑（策划假设） | 画面分工 | 新增信息 |
|---|---|---|
| 卖的是什么？ | KV1 展示完整架体 | 厨房伸缩收纳架 |
| 怎么调宽度？ | KV2 按说明书演示 | 调节动作 |
| 台面放得下吗？ | 尺寸图标注两端外沿 | 外宽 40–60 厘米，另核对深度 |

“宽度可调、自由伸缩、按需调宽”合并成一个卖点。尺寸仅为此教学输入，不能迁移到别的商品。[查看去重与文案规则](references/copy-quality-rules.md)

### 交给设计师

> 这是商品原图和规格表，按淘宝主图和详情页直接交完整方案。每张图给画面、最终文案、排版、独立生图 Prompt 和禁止项。保持包装与 Logo，文案留白后排。

[单张执行卡模板](references/output-contracts.md#3-单张图执行卡) · [更多使用示例](examples/README.md) · [榴莲旧稿的证据审查](examples/durian-worked-example.md)

## 如何控制交付内容

| 你说什么 | 收到什么 |
|---|---|
| 只给标题 / 只要文案 | 简洁版，直接给可用文字 |
| 先给分镜 / 检查这套图 | 标准版，给对应阶段的方案或修订与自审记录 |
| 完整方案 / 给设计师开工 | 专业版，给分镜、逐图执行卡、证据和自审记录 |

“直接做”会跳过选填偏好。缺商品名时，先让你提供名称或授权据图拟名。已给名称或可用的品类名就沿用。

1. **核对事实**。建立证据账本，记录来源、适用 SKU 和条件。缺证据的内容删去或改用有依据的表达。
2. **规划画面**。按买家顾虑分配图片任务，锁定外观与风格（Style Lock），合并重复卖点。
3. **逐图执行**。默认后期排版。明确要求且文字够短时可让模型出字，无字版位只展示真实商品。
4. **交付前复核**。检查证据与合规、转化逻辑、视觉层级、一致性和可执行性。适用维度低于 80 分就重写，最多两轮。未达标内容不交作终稿。

[中文运行规则](SKILL.md) · [English rules](SKILL.en.md) · [文案规格与移动端字号](SKILL.md#图内文案规格默认建议值不是平台规定)

## 开工前的选填问卷

做方案前会问一次：平台、产出范围、人群与场景、核心卖点、风格、价格与促销、必须保留或禁止的元素、图内文字、参考资料。已经给过的不再问；不答或说“直接做”就按默认假设继续。

## 支持平台

| 国内 | 跨境 / DTC |
|---|---|
| 淘宝 / 天猫 | Amazon Listing / A+ / Brand Story |
| 京东 | Shopify / DTC PDP |
| 拼多多 | TikTok Shop |
| 抖音小店 | Temu |
| 小红书商品图 / 笔记封面 | Shopee / Lazada |
| 视频号封面 / 微信小店商品图 | 其他商品详情页场景 |

[多平台 Playbook](references/platform-playbooks.md) 提供视觉策略。尺寸、叠字、类目限制和当前审核要求按站点查[官方出处](references/source-notes.md)。

## 效果展示

视觉风格参考，点击看大图。

<div align="center">
  <table>
    <tr>
      <td align="center" width="33%">
        <a href="assets/showcase/figure-multi-angle.jpg">
          <img src="assets/showcase/thumbs/figure-multi-angle-thumb.jpg" alt="手办多角度产品视图" width="260">
        </a><br>
        <strong>多角度产品表达</strong>
      </td>
      <td align="center" width="33%">
        <a href="assets/showcase/figure-desktop-scene.jpg">
          <img src="assets/showcase/thumbs/figure-desktop-scene-thumb.jpg" alt="桌面陈列场景图" width="260">
        </a><br>
        <strong>真实场景详情模块</strong>
      </td>
      <td align="center" width="33%">
        <a href="assets/showcase/lumina-pendant-lamp.jpg">
          <img src="assets/showcase/thumbs/lumina-pendant-lamp-thumb.jpg" alt="玻璃吊灯质感主图" width="260">
        </a><br>
        <strong>材质与光影表达</strong>
      </td>
    </tr>
  </table>
</div>

## 安全边界

国内主图、详情图和局部改稿都要过[广告合规检查](references/compliance-rules.md#10-国内主图详情图文案执行)。不编造销量、认证、功效、对比、价格和评价。必要引证、优惠条件和法定声明保留在消费者可见位置。需要法定广告审查但缺材料时，停止生成待发布的促销稿。

简洁版也执行这些检查。实际成图的文字、包装保真与手机可读性另行验收。项目不提供最终法律意见，不保证平台过审，不自动上架。

## 手动安装

<details>
<summary>展开 Codex、Claude Code 与 Claude.ai 安装步骤</summary>

macOS / Linux：

```bash
git clone --depth 1 https://github.com/feichanggege/ecommerce-visual-copywriting-skill.git
mkdir -p ~/.codex/skills/ecommerce-visual-copywriting
cp -r ecommerce-visual-copywriting-skill/SKILL.md \
      ecommerce-visual-copywriting-skill/SKILL.en.md \
      ecommerce-visual-copywriting-skill/LICENSE \
      ecommerce-visual-copywriting-skill/agents \
      ecommerce-visual-copywriting-skill/references \
      ecommerce-visual-copywriting-skill/examples \
      ecommerce-visual-copywriting-skill/scripts \
      ~/.codex/skills/ecommerce-visual-copywriting/
```

Windows PowerShell：

```powershell
$ErrorActionPreference = 'Stop'
git clone --depth 1 https://github.com/feichanggege/ecommerce-visual-copywriting-skill.git
New-Item -ItemType Directory -Force "$env:USERPROFILE\.codex\skills\ecommerce-visual-copywriting" | Out-Null
Copy-Item -Recurse ecommerce-visual-copywriting-skill\SKILL.md,ecommerce-visual-copywriting-skill\SKILL.en.md,ecommerce-visual-copywriting-skill\LICENSE,ecommerce-visual-copywriting-skill\agents,ecommerce-visual-copywriting-skill\references,ecommerce-visual-copywriting-skill\examples,ecommerce-visual-copywriting-skill\scripts "$env:USERPROFILE\.codex\skills\ecommerce-visual-copywriting\"
```

### Claude Code

手动安装使用相同文件集合，把上面目标目录换成 `~/.claude/skills/ecommerce-visual-copywriting/`（个人），或项目内 `.claude/skills/ecommerce-visual-copywriting/`。Codex 项目安装可使用项目内 `.codex/skills/ecommerce-visual-copywriting/`。不要只复制 `SKILL.md` 而漏掉 references。

也可以在 Claude Code 中使用仓库自带的 marketplace：

```text
/plugin marketplace add feichanggege/ecommerce-visual-copywriting-skill
/plugin install ecommerce-visual-copywriting@ecommerce-visual-copywriting-skill
```

检查插件列表或重启会话确认加载；发布者可运行 `claude plugin validate .`。本仓库根目录的 `SKILL.md` 由根 Skill 插件机制加载，元数据在 `.claude-plugin/plugin.json`。[官方 Skill 路径](https://code.claude.com/docs/en/skills) · [marketplace 安装说明](https://code.claude.com/docs/en/plugin-marketplaces)。

### Claude.ai 上传 ZIP

在仓库目录生成轻量包：

```text
python tools/package-skill.py --output dist/ecommerce-visual-copywriting.zip
```

ZIP 内只有一层 `ecommerce-visual-copywriting/` Skill 文件夹，包含入口、英文版、agents、references、examples、计数脚本与许可证，不含 `.git`、工程测试或展示原图。按 Claude 当前界面的 **Customize → Skills → 创建/上传 Skill** 上传 ZIP 并启用；账号/组织须开放相应能力及代码执行。[官方上传说明](https://support.claude.com/en/articles/12512180-use-skills-in-claude)。

</details>

## 验证与贡献

[![skills.sh](https://skills.sh/b/feichanggege/ecommerce-visual-copywriting-skill)](https://skills.sh/feichanggege/ecommerce-visual-copywriting-skill)

```bash
python tools/verify-skill.py
python -m unittest discover -s tests -v
```

[34 个提示场景](test-prompts.json) · [检查真实输出的方法](examples/README.md#自动检查实际输出) · [中文分享图](assets/social-preview.png) · [贡献说明](CONTRIBUTING.md) · [工作流](.github/workflows/verify.yml) · [更新记录](CHANGELOG.md) · [MIT](LICENSE)

当前分支的未发布改动见更新记录。历史发布版 [v3.0.0](https://github.com/feichanggege/ecommerce-visual-copywriting-skill/releases/tag/v3.0.0) 的内容与当前分支有差异。
