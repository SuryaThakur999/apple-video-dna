# Install
1. `git clone https://github.com/SuryaThakur999/apple-video-dna`
2. Put `skills/apple-video-dna` where your agent loads skills:
   - Claude Code: `~/.claude/skills/` (or `.claude/skills/` in a project).
   - Codex CLI: `$CODEX_HOME/skills` (default `~/.codex/skills`). Source: the skill-installer in github.com/openai/codex.
   - Cursor: `.cursor/skills/`, `.agents/skills/`, `~/.cursor/skills/` or `~/.agents/skills/`. Source: cursor.com/docs/skills.
   - Any other agent: put the folder wherever it loads SKILL.md-format skills, or use the paste prompt in `skills/apple-video-dna/PROMPT.md`.
3. Set up the tools, from the skill folder:
   ```bash
   cd skills/apple-video-dna
   pip install pillow numpy jsonschema   # required (jsonschema only for scripts/validate_schema.py)
   pip install playwright          # optional, HTML renderer only (uses your installed Chrome)
   bash scripts/fetch_fonts.sh     # Inter (SIL OFL) into fonts/; falls back to Liberation/DejaVu offline
   bash scripts/doctor.sh          # PASS/FAIL per tool; fails only if a required tool is missing
   ```
   Also needs ffmpeg and Python 3 on your PATH. Playwright and Chrome are optional.
4. Ask your agent: "make a product film for <product>".
Builds 15-second films end to end. No paid APIs, no accounts.
