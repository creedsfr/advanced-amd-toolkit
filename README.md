# Advanced AMD Toolkit

**Make intraday market structure easier to inspect.**

[![Source checks](https://github.com/creedsfr/advanced-amd-toolkit/actions/workflows/source-check.yml/badge.svg)](https://github.com/creedsfr/advanced-amd-toolkit/actions/workflows/source-check.yml)
![Pine v6](https://img.shields.io/badge/Pine_Script-v6-4457C0)
![MPL 2.0](https://img.shields.io/badge/License-MPL_2.0-169873)
![Runtime status](https://img.shields.io/badge/TradingView-runtime_unverified-orange)

[Editions](#choose-an-edition) · [Installation](#install-in-tradingview) · [Behavior](docs/behavior.md) · [Runtime verification](docs/verification.md)

An open-source TradingView chart-annotation toolkit for studying intraday market structure and session-range behavior. It is an **indicator**, not a strategy, execution system or independently validated trading edge.

## Choose an edition

| Edition | Use case | Status |
|---|---|---|
| [AMD Lite](pine/amd_lite.pine) | Small, readable standalone companion: range, sweeps, displacement, relative divergence, EMA and VWAP | Pine v6 source; TradingView execution still needs verification |
| [Advanced AMD v1.2](pine/advanced_amd_v1_2.pine) | Existing feature-rich toolkit, including TFO killzones, pivot/range visualization, structure and zones | Original saved revision; unmodified; TradingView execution not verified here |

Start with Lite for a manageable codebase and straightforward behavior, or inspect the full edition for more advanced modules.

## Install in TradingView

1. Open a standard intraday candlestick chart in TradingView.
2. Open **Pine Editor**, create a blank indicator, and paste the complete contents of the desired `.pine` file.
3. Save and add it to the chart. Check for editor errors.
4. Configure the session, timezone, and (if enabled) comparison symbol.
5. For alerts, select the named condition and use once-per-bar-close frequency.

Using the Pine source on TradingView is optional; this repository does not require a paid data feed or distribute market data. The default comparison symbol may not be available on every account or feed. No broker access or credentials are required.

## AMD Lite range lifecycle

```mermaid
flowchart LR
    A["Observed session entry"] --> B["Forming high / low"]
    B --> C{"Continuous exit?"}
    C -->|"Yes"| D["Locked range"]
    C -->|"No"| E["Incomplete; suppress"]
    D --> F["Confirmed wick + close inside"]
    F --> G["One marker per boundary"]
    D --> A
    E --> A
```

## AMD Lite behavior

- **Session range:** Accumulates high/low during an observed session, locks them at the first outside-session bar after an uninterrupted observed range, and clears them when the next observed range starts.
- **Boundary sweep:** First confirmed wick beyond either locked boundary with a close strictly inside both boundaries. No prediction or entry instruction.
- **Displacement:** Confirmed candle body must exceed the configured fraction of the previous ATR and candle range.
- **Relative divergence:** Experimental rolling-range comparison. The current chart extends beyond its previous N-bar high/low while its comparison does not. Requires matching timestamps and source values; not a traditional pivot-based SMT indicator.
- **Context:** Optional chart EMA and built-in session VWAP, neither used to filter the annotations.

See [behavior and limitations](docs/behavior.md) and [verification checklist](docs/verification.md).

## Development and status

Run the source checks from the repository root:

```sh
python -m unittest discover -s tests -v
```

These checks verify source integrity and declarations, **not** Pine compilation or alert behavior. The Pine Editor and replay checklist are mandatory before labeling either source runtime-verified. There are no claimed win rates or profit statistics.

## Attribution and license

This repository is distributed under MPL 2.0. The existing Advanced AMD v1.2 includes **ICT Killzones & Pivots [TFO]** by tradeforopp, under its original MPL 2.0 notice: [upstream TradingView script](https://www.tradingview.com/script/nW5oGfdO-ICT-Killzones-Pivots-TFO/). The full existing source has been retained byte-for-byte, including this attribution. Lite is separately authored and carries MPL 2.0. See [LICENSE](LICENSE) and [NOTICE](NOTICE.md). Neither TFO nor TradingView endorses this project.

Contributions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md).
