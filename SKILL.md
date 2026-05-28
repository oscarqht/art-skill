---
name: art-skill
description: Generate images from user requirements using bundled character reference images and style prompts. Use when an agent needs to create image-generation prompts or images that preserve consistent named characters from resources/characters and select the most suitable style prompt from resources/prompts/styles, including anime watercolor, delicate children's illustration, soft flat illustration, or unspecified visual styles.
---

# Art Skill

Use this skill to generate images from a user's requirements while keeping recurring characters visually consistent.

## Resource Map

Character references live in `resources/characters/`:

| Character | File | Match when the user mentions |
| --- | --- | --- |
| Daddy Brown Bear | `2. character - daddy brown bear.png` | daddy, dad, father, papa, brown bear |
| Mommy Polar Bear | `3. character - mommy polar bear.png` | mommy, mom, mother, mama, polar bear |
| Isaac Koala | `4. character - isaac koala.png` | isaac, koala |
| Joseph Seal | `5. character - joseph seal.png` | joseph, seal |
| Grandmother Panda | `6. character - grandmother panda.png` | grandmother panda, grandma panda, granny panda |
| Grandfather Panda | `7. character - grandfather panda.png` | grandfather panda, grandpa panda |
| Grandma Sheep | `8. character - grandma sheep.png` | grandma sheep, grandmother sheep, sheep |
| Wong the Dog | `9. character - wong the dog.png` | wong, dog |

Style prompts live in `resources/prompts/styles/`:

| Style file | Use for |
| --- | --- |
| `Anime style.md` | Japanese anime, sketchy anime, watercolor anime, exaggerated pose or expression, childlike doodle energy |
| `Delicate illustration.md` | delicate, whimsical, fairy-tale, nursery, Scandinavian, pastel, hand-drawn children's book or postcard style |
| `Illustration style.md` | soft flat-color, tonal, calm, dreamy slice-of-life, no-lineart illustration; also a strong default when the user gives no style |

## Workflow

1. Parse the user's request for scene, characters, mood, style, output format, aspect ratio, and any continuity requirements.
2. Select every matching character image from `resources/characters/`.
   - If the user names a bundled character, role, species, or alias, use that character's image as a reference input.
   - If the user asks for a family or group, include all matching family members that are semantically implied.
   - If the wording is ambiguous and multiple bundled characters could match, prefer explicit species over role. If no species is given, choose the most natural match and state which reference was used.
   - Do not invent a new design for a bundled character. Preserve identity, proportions, colors, clothing, and distinctive features from the reference image while adapting pose, expression, and action to the requested scene.
3. Select the style prompt from `resources/prompts/styles/`.
   - Use the exact style file when the user asks for a related style.
   - If the user gives no specific style, decide based on scene intent. Prefer `Illustration style.md` for calm story scenes, `Delicate illustration.md` for cute nursery/fairy-tale scenes, and `Anime style.md` for dramatic or exaggerated scenes.
4. Compose the generation prompt:
   - Keep the user's concrete scene requirements intact.
   - Add a short character-consistency instruction naming the selected reference images.
   - Include the selected style prompt. Preserve negative constraints from the style file when present.
   - Add requested aspect ratio, size, text, or composition constraints.
5. Generate the image with the host agent's image-generation tool.
   - Pass selected character PNGs as image references whenever the tool supports image inputs.
   - If no image-generation tool is available, return the final generation prompt plus the selected reference file paths and style file path.
6. In the final response, provide the generated image when available. Otherwise provide only the prompt and reference list needed to run generation elsewhere.

## Optional Helper

Use `scripts/select_assets.py` to get deterministic first-pass asset selection:

```bash
python3 scripts/select_assets.py "Daddy Brown Bear and Isaac Koala having tea in a delicate nursery illustration"
```

Treat the script output as a starting point. Agent judgment still controls the final selection when the user intent is clearer than keyword matching.
