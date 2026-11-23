# From input to finished deck

## Intake

Use a single practical prompt only for information that is missing and matters:

> Send whatever you already have: a recording or transcript, a draft script, detailed notes for each slide, or the existing deck. If there are numbers, code, screenshots or reference slides you want to use, send those too. Tell me the audience, speaking time or slide limit if any of those are fixed.

If an audio tool can read the supplied recording, use it; a transcript is also a valid input. Preserve the speaker's intent, even when the raw transcript is messy. A user's page guide may already settle the order or specify exact layouts. Bring existing plain text notes, chart exports and data tables together before asking for material again.

## Make a practical storyboard

For each main slide, capture:

| Field | What to write |
| --- | --- |
| Audience question | What should a listener understand after this slide? |
| Takeaway | A direct sentence that can become the title or speaker line. |
| Evidence | Dataset, code location, screenshot, reference figure, or explicitly illustrative input. |
| Layout | Chosen source deck and slide, intended chart or visual, and why it fits. |
| Optional second layout | Use when there is a meaningful tradeoff, such as one concise side-by-side view or two pages with readable detail. |

Use the user's sequence as the basis. A rough recording may naturally become problem, evidence, decision and next step. An investigation can follow rationale, preparation, test, findings and fit for use. Adapt the pages to the material and time available.

## Pick the right evidence and visual

Use [the plot decision guide](plot-decisions.md) when the story depends on choosing or comparing figures. Its examples link to the original layouts.

- Use a timeline when sequence matters, grouped bars for one outcome across categories, a scatter plot for two measured dimensions, and paired views when cases should be compared directly.
- Use native tables for exact lookups, worked calculations and parameters. Show a small example in the story if it explains the result, and give the full table a home in the appendix if useful.
- Use actual interface screenshots for product workflows. Keep enough context to orient the audience and crop for legibility.
- For numeric comparisons, record the source, unit, time span, population and calculation. Check labels and headline claims against the underlying numbers. Different metrics can answer different questions. Say which question each chart answers.
- If an expected source is absent, use a clearly labeled illustration where appropriate, flag that the number needs evidence, or leave the comparison out until verified.

## Editing and delivery

On a requested edit, work from the exact supplied deck version. Inspect the target and its nearby slides, preserve native content, render the edits, and check the surrounding layout. If the original has editable charts, keep the data and formatting intact unless the requested change calls for an update.

On a full deck, inspect readability and order, confirm slide count when the user specifies it, and verify important figure values with the underlying source. Match the user's typography and chapter navigation when supplied. Apply the appropriate `ppt-master` route for native editing or generation if that skill is available, and use the live presentation or local PowerPoint workflow suited to the requested deliverable.

For speaker notes or a script, preserve the slide sequence and mark slide numbers. Explain the reason and result in spoken language and add short chapter transitions when helpful. Estimate timing from spoken words and leave room to click through figures.
