# Release verification checklist

Pine Script requires the TradingView runtime, which is not part of standard Python CI. The existing full version and the new Lite file must pass these manual checks before claiming a runtime-tested release.

- [ ] Open each file in TradingView Pine Editor and save with zero compilation errors.
- [ ] Add each to a standard intraday chart with data and the default settings. No runtime errors.
- [ ] Change session timezone and chart interval (e.g. 1m, 5m, 15m). Compare aligned endpoints to chart candles manually.
- [ ] Load a chart starting halfway through the selected session. Lite must not lock an unobserved start.
- [ ] Check an overnight session and a day with missing bars. Confirm discontinuous ranges do not lock.
- [ ] Confirm each wick-through-and-close-back marker fires once per boundary per observed range.
- [ ] Check a wide candle that crosses both sides and closes inside.
- [ ] Verify the displacement thresholds against prior ATR and candle body/range.
- [ ] Compare two available, time-aligned instruments. Test both divergence directions, unavailable comparison symbol and different trading sessions.
- [ ] Enable and disable EMA, VWAP and divergence; confirm plots and status reflect the settings.
- [ ] Replay and reload the chart. Inspect marker timing and document any discrepancies.
- [ ] Create each alert using bar-close frequency and verify a qualifying replay/live event where supported.
- [ ] For Advanced v1.2, test module toggles, long histories, drawing limits, and runtime load on each intended timeframe.

Record date, symbol, timeframe, Pine editor result, and any remaining issue in the release notes. Do not mark a box based on source inspection alone.
