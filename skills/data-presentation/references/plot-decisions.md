# Choosing and checking plots

Begin with the comparison the audience needs to make. Write the takeaway in one sentence and name the evidence that would support it. Use this guide to pick the visual and the closest editable layout when figures carry the story.

## Match the visual to the question

| Audience question | Useful visual and layout | Forecasting reference |
| --- | --- | --- |
| Which method is more accurate? | Grouped bars or dots with a common scale. Keep method colors and order consistent. Label the change against the benchmark when it helps the decision. | 19, 20 |
| Is performance consistent across cases? | Use a scatter plot for average error versus site-to-site spread. Use a ranked dot plot or distribution to show the median, variation and high-error tail. | 15–18, 21–22 |
| How did the eligible population get smaller? | Show counts at each sequential screening step. Label each condition and report the final count against the initial population. For a rate by group, show both the numerator and the denominator. | 23 |
| Where does the method work or break down? | Use matched actual-versus-forecast plots for a good and a poor case. Pair the original time resolution with the resolution used for scoring. If the outcome is a period total, a cumulative view shows where the gap builds. | 24–26 |
| What happens as the forecast window grows? | Use a line chart with labeled points. Small multiples can separate the overall cohort and groups while preserving a common scale. Show elapsed time on a numeric axis when distance between windows matters. | 27–28 |
| What was actually changed or calculated? | Use annotated before-and-after traces for data preparation and a small worked table for calculations. Show exactly which dates, rows, or totals support the point. | 8, 14, 33, 39 |

## Keep each comparison on one basis

For each chart, record the source, population, unit, time or evaluation period, metric definition, aggregation order and which model settings were used. Compare methods against the same actuals and alignment where possible. When a figure repeats a result from another slide, check the actual values, not just the formatting.

The original Forecasting deck needed two distinct explanations:

- **Monthly accuracy by forecast window** uses the same saved annual forecasts and settings. Each point averages the monthly errors in the first N months. The 12-month point repeats the yearly monthly result, **33.62%** for Log Prophet. A plot of month 1, month 2, and onward would measure each individual lead month and answer a different question.
- **Window-total accuracy** adds up each forecast window first, then computes the site's percentage error. The figures in that experiment also use separately tuned settings. The **25.35%** 365-day result has its own metric label, chart and conclusion. Daily MAPE is another comparison for daily predictions.

## Make the evidence readable

- Use the same scale across panels when the audience needs to compare the size of differences. Use linear scaling when the audience needs to read changes in original units. If a log scale helps reveal the distribution, label it clearly and check that the values can be shown on it.
- A capped axis can make the center readable. Report how many points fall outside the shown range and the most extreme value when relevant. Keep those points in full-sample statistics. The Forecasting distribution views stop at 150% while retaining all sites in the reported summaries.
- A curve can follow the timing of peaks and still be too high or too low. Check the level, size of peaks and sustained bias next to the score. On a forecast chart, mark where testing begins and distinguish actuals, predictions and any missing or partial periods. Annotate a business change at the supported date precision.
- Choose examples that illustrate a specific mechanism and label them as examples. Reuse the same chart structure for the good and poor cases. Pull predictions from the stated configuration and test period. Show the cohort result elsewhere if the examples are being used to explain an overall finding.
- Match the deck's fonts and colors, and leave room for real axis labels and the legend. Keep data-bearing charts editable in PowerPoint when the format supports them. For a technical figure, retain the source data and readable labels wherever the figure is delivered.

The slide numbers refer to [the final Forecasting deck](../assets/forecasting-final-variations.pptx). Use the [layout library](template-library.md) to find the visual pattern in the personal deck or a comparable Slideworks page.
