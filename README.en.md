# E-commerce Visual Copywriting

Turn product photos and verified specifications into on-image copy, product galleries, PDPs and Amazon A+ briefs. Request one headline or a full designer handoff.

[中文](README.md) · **English** | [Quick Start](#quick-start) · [Examples](#examples) · [Platforms](#platforms) · [Safety](#safety)

## Can a shopper name the product?

> Revise the first image for a necklace listed as 飘带裙摆项链. We have the original name and a style reference, but no material certificate.

**Before**　波浪贴着锁骨 — “A wave along the collarbone”

**After**　飘带裙摆项链 — “Ribbon Skirt Necklace”

The revised Chinese headline keeps the supplied name and identifies the product without relying on a caption. The English wording illustrates its meaning. No metal, fit or performance claim has been added.

[See the headline comparison](assets/showcase-output.svg) · [Two original names](examples/README.md#example-7首图先说商品保留原始名字)

## Quick Start

```bash
npx skills add feichanggege/ecommerce-visual-copywriting-skill
```

[Manual installation](#installation-options) for Codex, Claude Code, the Claude plugin marketplace and Claude.ai.

## Examples

### Ask for just the line

> Rewrite “Unlock more possibilities” for the second image of a kitchen rack. Its width is adjustable according to the verified manual. Give me only the final line.

```text
Adjust to your counter width
```

### Plan a gallery

> Our three images all say the rack adjusts. The manual shows the adjustment mechanism and the drawing confirms an outer width of 40–60 cm. Combine repeated benefits and show me a storyboard first.

| Buyer concern (planning hypothesis) | Frame | New information |
|---|---|---|
| What is it? | Whole product | Adjustable kitchen storage rack |
| How does it adjust? | Demonstration | Motion shown in the manual |
| Will it fit? | Dimension diagram | Outer width 40–60 cm, depth to check separately |

Keep the demonstration and measured range distinct. The numbers apply only to this example.

### Hand off to a designer

> Use the attached product and packaging photos for Amazon US. Plan the gallery and A+ modules in English in one pass. Preserve the logo and packaging. Give me composition, copy, typesetting, a standalone image prompt and forbidden changes per frame.

[Output templates](references/output-contracts.md) · [More examples](examples/README.md) · [Durian artwork audit](examples/durian-worked-example.md)

## How it works

- **Copy only** returns the requested copy without process notes. Evidence and compliance checks still run.
- **Standard detail** covers the requested planning or revision stage with a review record.
- **Professional detail** includes execution cards and a review record for full plans and handoff.

“Just do it” skips optional preferences. If the product is unnamed, supply its name or authorize a descriptive name from a reference image.

1. Build an **Evidence Ledger** with sources, applicable SKU and conditions. Remove unsupported claims.
2. Map buyer concerns to the storyboard, consolidate repeated frames and lock the style. **Reference Fidelity** protects the real product and packaging.
3. Default to post-production typography. Render short text in the model only on request. Preserve no-overlay placements.
4. Review evidence, conversion logic, hierarchy, consistency and executability. Revise any applicable dimension below 80 up to twice. Withhold anything that still fails.

[Canonical skill](SKILL.md) · [English rules](SKILL.en.md) · [Copy quality](references/copy-quality-rules.md)

## Platforms

| China | Cross-border / DTC |
|---|---|
| Taobao / Tmall | Amazon Listing / A+ / Brand Story |
| JD | Shopify / DTC PDP |
| Pinduoduo | TikTok Shop |
| Douyin Shop | Temu |
| Xiaohongshu product images / note covers | Shopee / Lazada |
| WeChat Channels covers / WeChat Shop | Other PDP scenarios |

[Platform playbooks](references/platform-playbooks.md) cover creative strategy. Check [official sources](references/source-notes.md) for current placement, category, text and image restrictions.

## Showcase

Open any image for the full reference. The durian draft predates the evidence review. Its origin and cultivar claims lack original supporting material.

<div align="center">
  <table>
    <tr>
      <td align="center" width="50%">
        <a href="assets/showcase/musang-king-durian-main.jpg"><img src="assets/showcase/thumbs/musang-king-durian-main-thumb.jpg" alt="Complete portrait durian artwork, with no thumbnail crop" width="202"></a><br>
        <strong>Durian · draft for review</strong>
      </td>
      <td align="center" width="50%">
        <a href="assets/showcase/figure-multi-angle.jpg"><img src="assets/showcase/thumbs/figure-multi-angle-thumb.jpg" alt="Multi-angle product view" width="360"></a><br>
        <strong>Multi-angle Product View</strong>
      </td>
    </tr>
    <tr>
      <td align="center" width="50%">
        <a href="assets/showcase/figure-desktop-scene.jpg"><img src="assets/showcase/thumbs/figure-desktop-scene-thumb.jpg" alt="Lifestyle detail module" width="360"></a><br>
        <strong>Lifestyle Detail Module</strong>
      </td>
      <td align="center" width="50%">
        <a href="assets/showcase/lumina-pendant-lamp.jpg"><img src="assets/showcase/thumbs/lumina-pendant-lamp-thumb.jpg" alt="Material and lighting" width="360"></a><br>
        <strong>Material & Lighting</strong>
      </td>
    </tr>
  </table>
</div>

## Safety

Mainland China image copy and revisions use the [advertising checklist](references/compliance-rules.md#10-国内主图详情图文案执行). Preserve required citations, terms and notices. Never invent sales, reviews, claims, comparisons, prices or approvals. Withhold regulated promotions when statutory approval is missing.

Check actual artwork separately for text, packaging fidelity and mobile legibility. This skill does not provide final legal advice, guarantee approval or publish listings.

## Installation options

<details>
<summary>Codex, Claude Code, plugin marketplace and Claude.ai</summary>

For a smaller checkout use `git clone --depth 1 https://github.com/feichanggege/ecommerce-visual-copywriting-skill.git`.

Copy `SKILL.md`, `SKILL.en.md`, `LICENSE`, `agents/`, `references/`, `examples/` and `scripts/` into your chosen skill folder:

| Runtime | Personal folder | Project folder |
|---|---|---|
| Codex | `~/.codex/skills/ecommerce-visual-copywriting/` | `.codex/skills/ecommerce-visual-copywriting/` |
| Claude Code | `~/.claude/skills/ecommerce-visual-copywriting/` | `.claude/skills/ecommerce-visual-copywriting/` |

Claude Code marketplace installation:

```text
/plugin marketplace add feichanggege/ecommerce-visual-copywriting-skill
/plugin install ecommerce-visual-copywriting@ecommerce-visual-copywriting-skill
```

Check the plugin list/restart the session to confirm loading. Maintainers can run `claude plugin validate .`. The root `SKILL.md` is loaded as a single-skill plugin using `.claude-plugin/plugin.json`. [Official skill paths](https://code.claude.com/docs/en/skills) · [marketplace documentation](https://code.claude.com/docs/en/plugin-marketplaces).

For Claude.ai, build the minimal ZIP:

```text
python tools/package-skill.py --output dist/ecommerce-visual-copywriting.zip
```

It contains one `ecommerce-visual-copywriting/` folder with the runtime files, examples, copy counter and license, excluding Git history, tests and showcase originals. Upload/enable it under **Customize → Skills → Create/Upload a skill** when your account/organization allows Skills and code execution. [Official upload guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

</details>

## Verification and contributions

[![Verify](https://github.com/feichanggege/ecommerce-visual-copywriting-skill/actions/workflows/verify.yml/badge.svg)](https://github.com/feichanggege/ecommerce-visual-copywriting-skill/actions/workflows/verify.yml)
[![skills.sh](https://skills.sh/b/feichanggege/ecommerce-visual-copywriting-skill)](https://skills.sh/feichanggege/ecommerce-visual-copywriting-skill)

```bash
python tools/verify-skill.py
python -m unittest discover -s tests -v
```

[34 scenarios](test-prompts.json) · [Transcript format](examples/README.md#自动检查实际输出) · [Contributing](CONTRIBUTING.md) · [Workflow](.github/workflows/verify.yml) · [Changelog](CHANGELOG.md) · [MIT](LICENSE)

The [v3.0.0 release](https://github.com/feichanggege/ecommerce-visual-copywriting-skill/releases/tag/v3.0.0) predates the unreleased changes on this branch.
