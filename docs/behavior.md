# AMD Lite behavior and limitations

## Session range

Use standard intraday candles and a chart interval whose bars align with both endpoints of the selected session. The range is initialized only at an observed transition into the session; a first loaded bar inside the range is not enough. The indicator invalidates a detected discontinuity during the range or immediately on exit, and does not fabricate missing prices. A dataset that omits the first session bars can still appear to enter the range late; a vendor calendar and complete data are not available to Pine here. Check the range manually.

If the chart displays only regular hours and the chosen range is outside those hours, the range is unavailable. Choose compatible data/session settings. Overnight ranges use the chosen timezone. Do not interpret bars that span session boundaries as precise range boundaries.

## Sweeps

For locked high H and low L:
- High-side sweep: high > H and L < close < H.
- Low-side sweep: low < L and L < close < H.
- Each side emits at most once per range; a wide candle may emit both.
- A close outside the entire range does not qualify. This is chart annotation, not a directional trade signal.

## Displacement

For prior ATR A, candle body B, and candle range R, B must satisfy both configured thresholds, A and R must be positive, and the candle must be confirmed. No future pivots are used in this companion.

## Relative ranges

The comparison checks the preceding N bars, not synchronized swing highs/lows. Data can be delayed, missing, corrected or session-misaligned. Matching timestamps alone cannot guarantee completeness or comparable market structure. The marker is experimental and can persist on multiple consecutive qualifying bars.

## Realtime considerations

The annotation events gate on confirmed chart bars. The comparison's values may still differ after a feed correction or reload; Pine's external symbol data cannot be independently certified by this script. EMA/VWAP and range shading may move during a live candle. There is no claim of absolute non-repainting behavior. Use bar-close notifications and verify in chart replay.
