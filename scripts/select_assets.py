#!/usr/bin/env python3
"""Select bundled character references and a style prompt for an art request."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
from typing import Any


ROOT = Path(__file__).resolve().parents[1]

CHARACTERS = [
    {
        "name": "Daddy Brown Bear",
        "file": "resources/characters/2. character - daddy brown bear.png",
        "aliases": ["daddy", "dad", "father", "papa", "brown bear"],
    },
    {
        "name": "Mommy Polar Bear",
        "file": "resources/characters/3. character - mommy polar bear.png",
        "aliases": ["mommy", "mom", "mother", "mama", "polar bear"],
    },
    {
        "name": "Isaac Koala",
        "file": "resources/characters/4. character - isaac koala.png",
        "aliases": ["isaac", "koala"],
    },
    {
        "name": "Joseph Seal",
        "file": "resources/characters/5. character - joseph seal.png",
        "aliases": ["joseph", "seal"],
    },
    {
        "name": "Grandmother Panda",
        "file": "resources/characters/6. character - grandmother panda.png",
        "aliases": ["grandmother panda", "grandma panda", "granny panda"],
    },
    {
        "name": "Grandfather Panda",
        "file": "resources/characters/7. character - grandfather panda.png",
        "aliases": ["grandfather panda", "grandpa panda"],
    },
    {
        "name": "Grandma Sheep",
        "file": "resources/characters/8. character - grandma sheep.png",
        "aliases": ["grandma sheep", "grandmother sheep", "sheep"],
    },
    {
        "name": "Wong the Dog",
        "file": "resources/characters/9. character - wong the dog.png",
        "aliases": ["wong", "dog"],
    },
]

STYLES = [
    {
        "name": "Anime style",
        "file": "resources/prompts/styles/Anime style.md",
        "keywords": [
            "anime",
            "japanese",
            "manga",
            "watercolor anime",
            "watercolour anime",
            "sketchy",
            "doodle",
            "dramatic",
            "exaggerated",
        ],
    },
    {
        "name": "Delicate illustration",
        "file": "resources/prompts/styles/Delicate illustration.md",
        "keywords": [
            "delicate",
            "whimsical",
            "fairy tale",
            "fairytale",
            "nursery",
            "scandinavian",
            "pastel",
            "storybook",
            "postcard",
            "hand drawn",
            "hand-drawn",
        ],
    },
    {
        "name": "Illustration style",
        "file": "resources/prompts/styles/Illustration style.md",
        "keywords": [
            "soft flat",
            "flat color",
            "flat colour",
            "tonal",
            "calm",
            "dreamy",
            "slice of life",
            "slice-of-life",
            "no lineart",
            "no-lineart",
            "illustration",
        ],
    },
]


def contains_phrase(text: str, phrase: str) -> bool:
    pattern = r"(?<![a-z0-9])" + re.escape(phrase.lower()) + r"(?![a-z0-9])"
    return re.search(pattern, text) is not None


def score_aliases(text: str, aliases: list[str]) -> int:
    return sum(1 for alias in aliases if contains_phrase(text, alias))


def select_characters(query: str) -> list[dict[str, str]]:
    text = query.lower()
    selected = []
    for character in CHARACTERS:
        score = score_aliases(text, character["aliases"])
        if score:
            selected.append(
                {
                    "name": character["name"],
                    "path": str(ROOT / character["file"]),
                    "matched_aliases": [
                        alias for alias in character["aliases"] if contains_phrase(text, alias)
                    ],
                }
            )
    return selected


def select_style(query: str) -> dict[str, str | list[str]]:
    text = query.lower()
    best_style: dict[str, Any] | None = None
    best_matches: list[str] = []
    for style in STYLES:
        matches = [keyword for keyword in style["keywords"] if contains_phrase(text, keyword)]
        if len(matches) > len(best_matches):
            best_style = style
            best_matches = matches
    if best_style is None:
        best_style = STYLES[2]
    return {
        "name": best_style["name"],
        "path": str(ROOT / best_style["file"]),
        "matched_keywords": best_matches,
        "defaulted": not best_matches,
    }


def list_resources() -> dict[str, Any]:
    return {
        "characters": [
            {
                "name": character["name"],
                "path": str(ROOT / character["file"]),
                "aliases": character["aliases"],
            }
            for character in CHARACTERS
        ],
        "styles": [
            {
                "name": style["name"],
                "path": str(ROOT / style["file"]),
                "keywords": style["keywords"],
            }
            for style in STYLES
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Select art-skill character references and style prompt."
    )
    parser.add_argument("query", nargs="*", help="User image request")
    parser.add_argument("--list", action="store_true", help="List all known resources")
    args = parser.parse_args()

    if args.list:
        print(json.dumps(list_resources(), indent=2, ensure_ascii=False))
        return 0

    query = " ".join(args.query).strip()
    if not query:
        parser.error("query is required unless --list is used")

    result = {
        "query": query,
        "characters": select_characters(query),
        "style": select_style(query),
    }
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
