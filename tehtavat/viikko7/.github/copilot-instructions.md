# Week 7 project instructions

## Project setup

- This is a uv project. Use `uv` from `tehtavat/viikko7` for setup and commands, such as `uv sync` and `uv run python src/index.py`.
- Use the existing source code in `src/` as the starting point for changes.

## Reuse and game logic

- Reuse the existing code as much as possible.
- Do not reimplement the game logic. Preserve and reuse the existing game classes, game loop, move validation, scorekeeping, and AI implementations.
- Use `PeliTehdas` for creating games and keep player and AI variants integrated through `KiviPaperiSakset` and its subclasses.
- Make small, focused changes that preserve the existing behavior unless the task explicitly requires changing it.
