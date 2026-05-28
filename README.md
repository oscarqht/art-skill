# Art Skill

Agent skill for generating character-consistent image prompts and images from bundled references.

`SKILL.md` is the canonical workflow. The short version:

1. Parse the user image request for scene, characters, mood, style, format, and composition.
2. Select matching character reference images from `resources/characters/`.
3. Select the best style prompt from `resources/prompts/styles/`.
4. Compose the final generation prompt with the user's requirements, reference-image guidance, and style constraints.
5. Generate the image with the host agent's image tool, or return the prompt plus selected references when generation is unavailable.

## Resources

- `resources/characters/` contains recurring character reference PNGs.
- `resources/prompts/styles/` contains reusable style prompts:
  - `Anime style.md`
  - `Delicate illustration.md`
  - `Illustration style.md`
- `scripts/select_assets.py` provides deterministic first-pass character and style selection.

## Helper Usage

Select assets for a request:

```bash
python3 scripts/select_assets.py "Daddy Brown Bear and Isaac Koala having tea in a delicate nursery illustration"
```

List all known resources:

```bash
python3 scripts/select_assets.py --list
```

Treat helper output as a starting point. Agent judgment should still follow `SKILL.md`, especially for ambiguous family/group requests and character-consistency requirements.

## Agent Entry Points

`AGENTS.md`, `CLAUDE.md`, and `GEMINI.md` all point agents back to `SKILL.md` so the project has one source of truth.
