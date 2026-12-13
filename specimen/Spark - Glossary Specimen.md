---
title: Spark - Glossary specimen
category: Brand guideline
lede: Every token and component of the Spark glossary style, rendered by the same template the content pages use. Data below is illustrative.
updated: 24 Nov 2026
sources: "[spark.money/glossary/bitcoin-bond](https://www.spark.money/glossary/bitcoin-bond) · [spark.money/brand](https://www.spark.money/brand)"
---
## Palette
### Neutrals
```spark-swatches
Ink 0 | #0a0a0a | brand black
Page | #121212 | body bg
Ink 1 | #1a1a1a | buttons, nodes
Border | #202020 | rules
Ink 2 | #2a2a2a |
Ink 3 | #3a3a3a | node border
Ink 4 | #4a4a4a |
Grey | #aaaaaa |
Foreground | #fafafa | headings
```
### Accents
Restrained: colour is for emphasis and utility only.
```spark-swatches
Blue | #15b9eb | info
Green | #00c896 | positive
Red | #ff4d4d | danger
Yellow | #f2e863 | warning
Orange | #ff8c42 |
Purple | #8a2be2 |
BTC orange | #f7931a | highlight
```
### Text opacity ladder
| Token | Value | Use |
|---|---|---|
| `--fg` | 100% | headings, links, first table column |
| `--fg-70` | 70% | list items, table cells |
| `--fg-60` | 60% | paragraphs, lede |
| `--fg-40` | 40% | eyebrow, TOC label, table header |
| `--fg-30` | 30% | TOC idle items |

## Typography
### Scale
| Element | Size / line | Weight | Colour |
|---|---|---|---|
| H1 | 32 / 1.2 | 500 | `--fg` |
| H2 | 20 / 30 | 500 | `--fg` |
| H3 | 16 / 24 | 500 | `--fg` |
| Body | 16 / 1.6 | 400 | `--fg-60` |
| List | 15 / 1.7 | 400 | `--fg-70` |
| Meta | 13 / 19.5 | 400 | `--fg-40` |
### Inline styles
Body text with a [link](https://www.spark.money), **strong emphasis**, ==BTC-orange highlight==, and `inline code`.

## Components
### Flow diagram
```spark-flow
Issuer -> Platform -> *Token* -> Investor
Coupon -> Smart contract -> Wallet
caption: Asterisk-wrapped nodes are highlighted in BTC orange.
```
### Bar chart
```spark-bars
title: Illustrative values
unit: %
Alpha | 42
Beta | 27
Gamma | 13
caption: Hover a row to highlight it.
```
### Callouts
> [!info] Info
> Blue rule. For context and milestones.

> [!tip] Tip
> Green rule.

> [!warning] Warning
> Yellow rule. For risks.
### Table
| Feature | A | B |
|---|---|---|
| Settlement | T+2 | T+0 |
| Custody | CSD | Self-custody |
