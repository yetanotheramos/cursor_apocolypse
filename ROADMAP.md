# Cursor APOCOLYPSE Roadmap

Each milestone leaves the game in a state that can be opened and tried in a browser. Keep the implementation to HTML, CSS, and plain JavaScript. Milestones follow the priorities in `ideas.md` and must-haves in `plan.md`.

## Milestone 1 — Smallest playable version

- [x] Add a centered start button and a game area that fills the browser window.
- [x] On start, spawn cubes at random edges or corners. Move each in a straight line toward the cursor position recorded when it spawned.
- [x] Remove cubes after they leave the screen. End the run and show a simple game-over message when a cube touches the cursor or the cursor leaves the game area.
- [x] Keep spawn interval and cube speed fixed for this first version; no timer, score, difficulty ramp, or restart control yet.
- [ ] Open `index.html` in a browser and check that start, spawning, movement, cleanup, collision, and leaving the game area work. Reload the page to try again.

## Milestone 2 — Game mechanics

- [x] Increase spawn frequency over time and gradually increase cube speed to a maximum cap.
- [x] Show a survival timer throughout the run and the final time in the game-over state.
- [x] Add a restart control that starts a fresh run and resets the current timer and cubes.
- [ ] Open `index.html` in a browser and check the timer, difficulty increase, speed cap, both end conditions, final time, and restart.

## Milestone 3 — Personal best

- [x] Save the longest survival time in browser storage and display it on the start and game-over screens.
- [ ] Open `index.html` in a browser, set a new best, reload, and confirm it remains. Confirm a shorter run does not replace it.

## Milestone 4 — Polish

- [x] Choose nice-to-have polish: rename the game to Cursor APOCOLYPSE and visually dissolve colliding cubes, with no hitbox for the dissolve effect.
- [x] Implement the selected polish feature without removing or breaking completed must-haves.
- [ ] Open `index.html` in a browser and check each selected feature along with the core game loop.
