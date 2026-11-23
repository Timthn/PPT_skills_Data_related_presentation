# Worked case: Organic Traffic Forecasting

Use [the final deck](../assets/forecasting-final-variations.pptx) as an example of Tim's approach to a research presentation.

| Part | Slide range | Why it is there |
| --- | --- | --- |
| Background and Data | 1–8 | Connect the planning need to the chosen dataset, group definition and cleaning choices. |
| Models & Tuning | 9–13 | Explain the incumbent benchmark, why alternatives were tested, and how comparisons were set up. |
| Model Evaluation | 14–22 | Define the metric, compare average accuracy and site-to-site spread, then show group distributions. |
| Site Suitability | 23–26 | Turn a comparison into a practical screen. Show a good case, a case that missed after a shift, and a site excluded before testing. |
| Forecast in Practice | 27–31 | Explain what the research says about forecasting periods, close on how to use it, and show the product. |
| Research Appendix | 32–43 | Include validation method, fit counts, parameter choices and worked calculations. |

## Decisions worth borrowing

- **Start with the audience's use.** The main story evaluates monthly Organic predictions over a year because the audience needs monthly targets. It uses equal-site Monthly MAPE across 107 sites.
- **Keep comparable views on the same scoring basis.** The annual comparison and the 1-, 2-, 3-, 6- and 12-month comparison reuse the same annual forecasts. Log Prophet ends at 33.62% Monthly MAPE. The 25.35% annual-total result comes from a separate experiment that sums all sessions in a window before computing error, so it has its own metric label.
- **Show when to trust a result.** The stronger and weaker cases use comparable chart layouts. Together they explain how a favorable average can coexist with a poor outcome for a site whose pattern changed.
- **Leave a clear path to the details.** The main slides carry the result and rationale. The research appendix shows how the numbers were obtained. The section footer uses a short label and an active mark; adapt the chapter names to the new presentation.
- **Write for speech after the deck is stable.** Mark the published slide numbers, include a short rationale and takeaway, and bridge sections with a natural sentence. For timed talks, cut plot narration before removing key reasoning.
