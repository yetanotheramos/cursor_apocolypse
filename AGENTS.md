# Repository Guidelines

## Project Structure & Module Organization

This directory is currently an empty starting point; no application files, tests, or assets are present yet. Keep the game as a small static browser project: use `index.html` for the page, `styles.css` for presentation, and `game.js` for game behavior. Put any local images, sounds, or other media in `assets/`. Keep files at the repository root unless the project grows enough to benefit from folders.

## Build, Test, and Development Commands

There is no package manifest, build system, or test runner configured. Once `index.html` exists, open it in a modern browser to run the game. Keep the project dependency-free and use only HTML, CSS, and plain JavaScript; do not introduce a framework or build step without an approved change in scope.

## Coding Style & Naming Conventions

Use two spaces for indentation in HTML, CSS, and JavaScript. Use semantic, lowercase HTML; kebab-case for CSS classes and custom properties (for example, `.game-area`); and `camelCase` for JavaScript variables and functions. Prefer `const`, use `let` only when reassignment is needed, and keep game state and input handling easy to follow. No formatter or linter is configured.

## Testing Guidelines

No automated tests currently exist. For behavior changes, manually check the start button, cube spawning and movement toward the cursor, increasing difficulty, collision ending the game, and ending the game when the cursor leaves the play area. Check that the game can be started again if restart behavior is implemented. Do not claim checks passed unless you performed them.

## Commit & Pull Request Guidelines

This directory has no Git history, so no existing commit convention can be inferred. Use short, imperative commit subjects (for example, `Add cursor tracking`). Pull requests should explain the change, list manual checks performed, link related issues when available, and include a screenshot or short recording for visible UI changes.

## Contributor Instructions

Read the project's feature requirements and milestone documents before implementation, and treat them as the source of truth for game behavior. Work on one milestone at a time. If a requirement is ambiguous, state the assumption before making a consequential design choice. Avoid unrelated files and dependencies.
