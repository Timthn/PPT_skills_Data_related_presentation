# Template library

- **Slideworks, 303 pages:** [editable original](../assets/slideworks-business-case.pptx), source ID `slideworks`.
- **Forecasting, 43 pages:** [editable final variations](../assets/forecasting-final-variations.pptx), source ID `forecasting`.
- [Catalog](../assets/catalog.json) records deck ID, one-based slide order, title, keywords, supported visual elements and thumbnail. [Contact sheets](../assets/previews) contain all 346 slides.

## Fast shortlist

| What you need | Original Slideworks | Tim's variation |
| --- | ---: | ---: |
| Explain the problem and intended audience | 29 | 2 |
| Compare data sources or other candidates | 32 | 5 |
| Show how the work progressed | 101 | 3 |
| Explain steps with real outcomes | 110 | 7 |
| Explain an outcome with plot and numbers | 93 | 15–17 |
| Compare methods on two measures | 119 | 18 |
| Show overall and subgroup comparisons | 141 | 19–20 |
| Compare good and bad examples | Search evidence or case layouts | 24–26 |
| Compare one measure across time horizons | 141 as layout ancestor | 27–28 |
| Demonstrate a workflow | Search implementation layouts | 30 |
| Divide the story and the appendix | Search section dividers | 32, 37 |
| Show parameters and a worked calculation | Search tables | 39–43 |

The original-to-variation mappings in the index come from the saved deck notes. Other personal examples are directly searchable by their use.

## Find and use a page

Run the included Python script with a few English words for the slide job. Include the desired chart or content shape where relevant:

```text
python skills/data-presentation/scripts/pptx_library.py search "timeline stages outcomes"
python skills/data-presentation/scripts/pptx_library.py search "comparison grouped bars segments" --deck slideworks
```

Open the returned JPEG sheet and find the slide number printed under the thumbnail. For a closer view, open that exact slide in the editable source. Compare two or three candidates against the content shape and how much room the labels need. A strong result should be readable with the user's actual chart and audience language.

For a one-off reference, inspect the supplied template directly. To borrow layouts across decks, choose the target style first. Reuse each suitable composition with the target typography, colors, spacing, chart conventions and footer.

## Maintain the library

When adding a deck, put the original next to the two supplied decks in `assets`, add an ID and file entry to `library-sources.json`, and annotate useful pages in `layout-hints.json`. Keep the filename and version aligned to the slide numbers. The index builder reads real slide order from the OOXML package.

To regenerate previews on Windows with PowerPoint and Python with Pillow:

```powershell
powershell -File skills/data-presentation/scripts/render-library.ps1 -RenderDirectory .catalog-build/powerpoint
python skills/data-presentation/scripts/pptx_library.py build --renders .catalog-build/powerpoint
```

The builder also supports a metadata-only rebuild without PowerPoint or Pillow via `build` with no `--renders`. Existing committed previews make routine selection usable on any platform.
