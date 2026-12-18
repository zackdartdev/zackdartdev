# Maintaining the profile

GitHub renders static Markdown. Each language link opens a prebuilt README with its own SVG artwork. English is the default.

## Update a translation

Use Python 3.12 or later. The generator uses only the standard library.

1. Edit the matching row in `profile/translations.txt` for profile copy or `profile/stats.txt` for chart labels. Keep the language columns and row order intact. The final chart row holds month and weekday abbreviations.
2. Run the following commands from the repository root.

```sh
python profile/translate.py
git diff --stat
```

3. Check the five README previews, especially long project titles and labels. Commit the text files and generated pages together.

The generator uses the translations supplied in the catalogs. It runs offline and rebuilds the charts from the existing Brazilian Portuguese edition. The scheduled workflow also fetches fresh activity data through GitHub GraphQL and renders the charts in all five languages.

Edit project destinations in `profile/translate.py`. The artwork lives in `profile/gen_assets.py` and `profile/theme.py`. Direct edits to generated SVGs or Markdown will be overwritten on the next run.
