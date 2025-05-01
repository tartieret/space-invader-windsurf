# Space Invaders – Implementation Plan

## 1. Project Structure

```
game/
├── assets/               # Sprites, sound effects, music
│   ├── images/
│   └── sounds/
├── src/
│   ├── __init__.py
│   ├── main.py           # Entry-point & game loop
│   ├── config.py         # Global constants & settings
│   ├── player.py         # Player ship entity
│   ├── alien.py          # Alien entity & fleet logic
│   ├── projectile.py     # Bullets & collision helpers
│   ├── barrier.py        # Defensive barriers
│   ├── ui.py             # Menus, HUD, game states
│   └── sound.py          # Wrapper around pygame.mixer
├── tests/                # pytest test-suite
│   ├── conftest.py
│   └── test_*.py
├── requirements.txt      # Pinned deps (pygame, pytest, ruff, …)
├── README.md             # Installation & play instructions
└── docs/                 # Design docs & diagrams (optional)
```

## 2. Environment Setup

1. Create a Python ≥3.8 virtual environment (`python3 -m venv .venv`).
2. Define the list of python packages and save it in requirements.txt
3. Activate the venv and install dev requirements:

   ```bash
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

3. Configure Ruff as the formatter/linter (`pyproject.toml`).

## 3. Implementation Phases & Tasks

| Phase | Description | Key Tasks | Deliverables |
|-------|-------------|-----------|--------------|
| 1 | Boilerplate & CI | • Initialize git repo  • Create project skeleton  • Add `README.md`, `requirements.txt`, `pyproject.toml`  • Set up GitHub Actions (ruff + pytest) | Build passes CI |
| 2 | Game Window & Loop | • Initialize pygame  • Create a resizable 800×600 window  • Implement fixed-time game loop (60 FPS)  • Handle quit events | Blank window running at 60 FPS |
| 3 | Player Ship | • `Player` class with rect, speed, movement controls  • Draw sprite  • Boundary clamping | Ship moves left/right |
| 4 | Player Shooting | • `Projectile` class for player bullets  • Fire on spacebar with cooldown  • Render & update bullets | Bullets travel upward |
| 5 | Alien Fleet | • `Alien` class  • Generate 5×11 grid  • Horizontal movement & edge detection  • Descending step  • Basic animation (2-frame) | Aliens march left/right |
| 6 | Alien Shooting | • Random alien fires projectile  • Re-use `Projectile` with flag `from_alien`  • Add sound | Player must dodge |
| 7 | Collisions & Scoring | • AABB collision checks  • Destroy sprites & play explosion  • Award score by alien type  • Lose life on player hit | Functional gameplay loop |
| 8 | Barriers | • `Barrier` blocks with health per tile  • Render damage states  • Projectiles erode barriers | Barriers provide cover |
| 9 | Game States & UI | • `ui.py` manages Start, Pause, Game-Over, Victory  • Display HUD: score, high-score, lives, level  • Keyboard navigation | Fully navigable game |
|10 | Level Progression | • Increase speed & fire rate per level  • Persist high score to disk (`json`) | Multiple levels cycle |
|11 | Audio | • Add background loop  • SFX for shots, explosions, UI | Immersive sound |
|12 | Polish & Optimization | • Refactor modules  • Docstrings + typing  • Profile & optimize blits  • Icon, window title | Release candidate |

## 4. Testing Strategy

1. **Unit Tests**: Logic separated from pygame specifics (e.g., collision, fleet step). Use `pytest`.
2. **Integration Tests**: Headless pygame (`SDL_VIDEODRIVER=dummy`) to test high-level flows.
3. **Regression**: CI runs full test-suite and linter on each push.
4. **Manual Playtesting**: Ensure 60 FPS, input latency, difficulty balance.

## 5. Coding Standards

- PEP8 + Ruff for formatting & linting.
- Strict typing annotations (`from __future__ import annotations`).
- Google-style docstrings.
- Functions ≤50 lines where feasible.
- No global state except immutable config.

## 6. Continuous Integration

- **GitHub Actions** workflow:

  ```yaml
  jobs:
    test:
      runs-on: ubuntu-latest
      steps:
        - uses: actions/checkout@v3
        - uses: actions/setup-python@v4
          with:
            python-version: '3.10'
        - run: pip install -r requirements.txt
        - run: ruff check .
        - run: pytest
  ```

- Badge in `README.md`.

## 7. Estimated Timeline (Ideal-case)

| Week | Milestone |
|------|-----------|
| 1 | Phases 1–3 – Core loop & player controls |
| 2 | Phases 4–6 – Shooting & alien fleet |
| 3 | Phases 7–9 – Collisions, UI, barriers |
| 4 | Phases 10–12 – Levels, audio, polish, tests |

## 8. Risks & Mitigations

- **Pygame headless CI issues** → use dummy video driver.
- **Performance drops** → blit optimization, sprite batching.
- **Feature creep** → adhere to phased scope; extras logged as future enhancements.
- **Cross-platform sound** → test on Windows, macOS, Linux.

## 9. Future Enhancements

See `requirements.md` future list: power-ups, bosses, multiplayer, configurable keys.

---
*Document generated: 2025-05-01 08:18 PT*
