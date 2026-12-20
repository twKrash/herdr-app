# herdr-app

A mix of two Herdr app layouts: the look and sidebar of [Nightglass](https://github.com/PickleHik3/herdr-nightglass) with the
tools of [Herdr Power Tools](https://github.com/stefanoginella/herdr-powertools) (file explorer, editor, Git panel and diff,
project search, issues, quick actions, back/forward, go-to, usage dialog, machine stats).

Nightglass stays the UI. Power Tools' mods are used unmodified (one patch aside); this repo holds only what joins them:

| Path | What |
|---|---|
| `layouts/nightglass-powertools.json` | Nightglass's layout with Power Tools' blocks in its right panel and a small status strip |
| `overlay/mods/nightglass/` | The four Nightglass files we patch, plus two icons (dock buttons for every panel in the layout, an Editor toggle, `nightglass.toggle-*` keys, usage command) |
| `patches/file-editor-nvim.diff` | The one patch to a Power Tools mod: plain-text files open in your system (WSL) nvim in a terminal pane, and later files go to that nvim with `:drop` instead of a new pane; markdown, csv, svg, html, images, documents keep the built-in editor/preview |
| `tools/herdr-usage` | Nightglass's usage rings, read by Power Tools' collector; Claude falls back to the `nightglass-usage` HTTP script when the statusline has no reading or it is older than 10 minutes (Pi over claude-bridge never runs Claude Code's statusline) |
| `keys.json` | Alt+Shift+E / G / I: editor, Git, Issues |
| `scripts/sync.py` | Copies the above into a Herdr app home |

Upstream pins: Nightglass `123d563`, Power Tools `2b4ec19`. `git diff 8845fc2 -- overlay` shows exactly what we changed in Nightglass.
Set-up for a machine (or an agent doing it): [FOR-AGENTS.md](FOR-AGENTS.md).

## License

[MIT](LICENSE). Derived from Nightglass (MIT) and patches a Herdr Power Tools mod (Apache-2.0): see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
