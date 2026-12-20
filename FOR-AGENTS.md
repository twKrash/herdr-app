# Setting up herdr-app on a machine

Herdr home: `~/.config/herdr-app` (`$HERDR_APP_HOME`). On Windows with WSL, the app's home is `C:\Users\<you>\.config\herdr-app`; run the
steps below inside WSL (Settings → "wsl" names the distro) so `/mnt/c/Users/<you>/.config/herdr-app` is the home and `node`, `rg`, `git` come from WSL.

1. **Version.** `herdr-app --version` must be 0.1.19 or newer (tested on 0.1.21).
2. **Nightglass** at `123d563`: follow its FOR-AGENTS.md (copy `layouts`, `mods`, `themes`). Done when `mods/nightglass` exists.
3. **Power Tools** at `2b4ec19`: clone it elsewhere, then `python3 -I docs/sync-mods.py --home <home> --skip spotify-mini`
   (drop `--skip` on macOS). Needs Node 18+ and `rg` on the machine that runs the mods; `gh` for Issues and the Git panel's GitHub marks.
   Do not run Power Tools' installer: it switches the layout and writes its own keys.
4. **This repo:** `python3 -I scripts/sync.py [--home <home>]` (run it again after every Power Tools sync: that restores the pristine file-editor). It patches Nightglass's mod and file-editor (nvim), writes the layout, adds the three keys
   (never overriding yours) and installs `~/.local/bin/herdr-usage`. `--check` reports drift without changing anything.
5. **Check:** `herdr-app check <home>/mods/nightglass` (and the Power Tools mods), then `herdr-app do layout.switch --name nightglass-powertools`.
   Done when `<home>/layout.error` does not exist and the dock shows Editor, Files, Changes, Search and Issues buttons.
6. **Usage rings, Claude.** Power Tools reads Claude's limits from a cache that Claude Code's statusline helper writes. Copy the helper
   (`cp <home>/mods/agent-usage/claude-statusline.mjs ~/.local/bin/`) and wrap your statusline in `~/.claude/settings.json`:
   `"statusLine": {"type": "command", "command": "node ~/.local/bin/claude-statusline.mjs -- <your current statusLine command>"}`
   (use absolute paths). Optional: without it, or when its reading is over 10 minutes old, Claude's ring uses `~/.local/bin/nightglass-usage` (HTTP, install it from herdr-nightglass `tools/usage/`). Ask the person first: it edits their Claude settings. The ring fills after the next Claude reply.
   Codex needs nothing (`herdr-usage --online` asks the Codex CLI for current limits; remove `--online` from `USAGE_CMD` in `data.js` to stay offline).
