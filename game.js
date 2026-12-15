const gameArea = document.querySelector(".game-area");
const startButton = document.querySelector(".start-button");
const timerElement = document.querySelector(".timer");
const startPersonalBest = document.querySelector(".start-personal-best");
const gameOverMessage = document.querySelector(".game-over");
const gameOverText = document.querySelector(".game-over-message");
const gameOverPersonalBest = document.querySelector(".game-over-personal-best");
const restartButton = document.querySelector(".restart-button");
const healthDisplay = document.querySelector(".health-display");
const healthHearts = [...document.querySelectorAll(".health-heart")];
const cubes = [];

const personalBestStorageKey = "cursor-survival-personal-best";
const cubeSize = 20;
const startingSpawnIntervalMs = 900;
const fastestSpawnIntervalMs = 250;
const spawnIntervalDecreasePerSecond = 30;
const startingCubeSpeed = 150;
const maximumCubeSpeed = 360;
const cubeSpeedIncreasePerSecond = 8;
const maximumHealth = 3;
const invulnerabilityDurationMs = 500;

let pointerX = window.innerWidth / 2;
let pointerY = window.innerHeight / 2;
let isRunning = false;
let previousFrameTime = 0;
let elapsedTime = 0;
let nextSpawnTime = 0;
let health = maximumHealth;
let invulnerableUntil = 0;
let personalBest = loadPersonalBest();

window.addEventListener("pointermove", (event) => {
  pointerX = event.clientX;
  pointerY = event.clientY;
});

function spawnCube() {
  if (!isRunning) {
    return;
  }

  const side = Math.floor(Math.random() * 4);
  let x;
  let y;

  if (side === 0) {
    x = Math.random() * (window.innerWidth - cubeSize);
    y = 0;
  } else if (side === 1) {
    x = window.innerWidth - cubeSize;
    y = Math.random() * (window.innerHeight - cubeSize);
  } else if (side === 2) {
    x = Math.random() * (window.innerWidth - cubeSize);
    y = window.innerHeight - cubeSize;
  } else {
    x = 0;
    y = Math.random() * (window.innerHeight - cubeSize);
  }

  const targetX = pointerX - cubeSize / 2;
  const targetY = pointerY - cubeSize / 2;
  const directionX = targetX - x;
  const directionY = targetY - y;
  const distance = Math.hypot(directionX, directionY) || 1;
  const element = document.createElement("div");

  element.className = "cube";
  element.setAttribute("aria-hidden", "true");
  element.style.transform = `translate(${x}px, ${y}px)`;
  gameArea.append(element);

  cubes.push({
    element,
    x,
    y,
    directionX: directionX / distance,
    directionY: directionY / distance,
    isDissolving: false,
  });
}

function dissolveCube(cube) {
  cube.element.classList.add("cube--dissolving");
  cube.element.addEventListener(
    "animationend",
    () => cube.element.remove(),
    { once: true },
  );
}

function cubesOverlap(firstCube, secondCube) {
  return (
    firstCube.x < secondCube.x + cubeSize &&
    firstCube.x + cubeSize > secondCube.x &&
    firstCube.y < secondCube.y + cubeSize &&
    firstCube.y + cubeSize > secondCube.y
  );
}

function detectCubeCollisions() {
  for (let firstIndex = 0; firstIndex < cubes.length; firstIndex += 1) {
    const firstCube = cubes[firstIndex];

    if (firstCube.isDissolving) {
      continue;
    }

    for (
      let secondIndex = firstIndex + 1;
      secondIndex < cubes.length;
      secondIndex += 1
    ) {
      const secondCube = cubes[secondIndex];

      if (!secondCube.isDissolving && cubesOverlap(firstCube, secondCube)) {
        firstCube.isDissolving = true;
        secondCube.isDissolving = true;
        dissolveCube(firstCube);
        dissolveCube(secondCube);
        break;
      }
    }
  }

  for (let index = cubes.length - 1; index >= 0; index -= 1) {
    if (cubes[index].isDissolving) {
      cubes.splice(index, 1);
    }
  }
}

function formatTime(timeInSeconds) {
  const totalTenths = Math.floor(timeInSeconds * 10);
  const wholeSeconds = Math.floor(totalTenths / 10);
  const minutes = Math.floor(wholeSeconds / 60);
  const seconds = String(wholeSeconds % 60).padStart(2, "0");
  const tenths = totalTenths % 10;

  return `${minutes}:${seconds}.${tenths}`;
}

function loadPersonalBest() {
  try {
    return Number(window.localStorage.getItem(personalBestStorageKey)) || 0;
  } catch {
    return 0;
  }
}

function savePersonalBest() {
  try {
    window.localStorage.setItem(personalBestStorageKey, String(personalBest));
  } catch {
    // Keep the game playable if browser storage is unavailable.
  }
}

function updatePersonalBestDisplay() {
  const bestTimeText = `Personal best: ${formatTime(personalBest)}`;
  startPersonalBest.textContent = bestTimeText;
  gameOverPersonalBest.textContent = bestTimeText;
}

function updateHealthDisplay() {
  healthHearts.forEach((heart, index) => {
    const isFull = index < health;
    heart.textContent = isFull ? "♥" : "♡";
    heart.classList.toggle("health-heart--empty", !isFull);
  });
  healthDisplay.setAttribute("aria-label", `Health: ${health} of ${maximumHealth}`);
}

function endGame() {
  if (!isRunning) {
    return;
  }

  isRunning = false;
  if (elapsedTime > personalBest) {
    personalBest = elapsedTime;
    savePersonalBest();
  }
  updatePersonalBestDisplay();
  gameOverText.textContent = `Survival time: ${formatTime(elapsedTime)}`;
  gameOverMessage.hidden = false;
  restartButton.focus();
}

function animateCubes(frameTime) {
  if (!isRunning) {
    return;
  }

  const deltaTime = previousFrameTime
    ? (frameTime - previousFrameTime) / 1000
    : 0;
  previousFrameTime = frameTime;
  elapsedTime += deltaTime;
  timerElement.textContent = formatTime(elapsedTime);
  healthDisplay.classList.toggle(
    "health-display--invulnerable",
    frameTime < invulnerableUntil,
  );

  if (elapsedTime >= nextSpawnTime) {
    spawnCube();
    const spawnInterval = Math.max(
      fastestSpawnIntervalMs,
      startingSpawnIntervalMs - elapsedTime * spawnIntervalDecreasePerSecond,
    );
    nextSpawnTime = elapsedTime + spawnInterval / 1000;
  }

  const currentCubeSpeed = Math.min(
    maximumCubeSpeed,
    startingCubeSpeed + elapsedTime * cubeSpeedIncreasePerSecond,
  );

  for (let index = cubes.length - 1; index >= 0; index -= 1) {
    const cube = cubes[index];
    cube.x += cube.directionX * currentCubeSpeed * deltaTime;
    cube.y += cube.directionY * currentCubeSpeed * deltaTime;
    cube.element.style.transform = `translate(${cube.x}px, ${cube.y}px)`;

    const cursorTouchesCube =
      pointerX >= cube.x &&
      pointerX <= cube.x + cubeSize &&
      pointerY >= cube.y &&
      pointerY <= cube.y + cubeSize;

    if (cursorTouchesCube) {
      dissolveCube(cube);
      cubes.splice(index, 1);

      if (frameTime >= invulnerableUntil) {
        health = Math.max(0, health - 1);
        invulnerableUntil = frameTime + invulnerabilityDurationMs;
        updateHealthDisplay();

        if (health === 0) {
          endGame();
          return;
        }
      }

      continue;
    }

    const cubeLeftScreen =
      cube.x + cubeSize <= 0 ||
      cube.y + cubeSize <= 0 ||
      cube.x >= window.innerWidth ||
      cube.y >= window.innerHeight;

    if (cubeLeftScreen) {
      cube.element.remove();
      cubes.splice(index, 1);
    }
  }

  detectCubeCollisions();
  window.requestAnimationFrame(animateCubes);
}

function startGame() {
  if (isRunning) {
    return;
  }

  for (const cube of cubes) {
    cube.element.remove();
  }
  cubes.length = 0;
  elapsedTime = 0;
  health = maximumHealth;
  invulnerableUntil = 0;
  nextSpawnTime = startingSpawnIntervalMs / 1000;
  previousFrameTime = 0;
  timerElement.textContent = formatTime(elapsedTime);
  timerElement.hidden = false;
  startPersonalBest.hidden = true;
  gameOverMessage.hidden = true;
  healthDisplay.classList.remove("health-display--invulnerable");
  updateHealthDisplay();
  isRunning = true;
  startButton.hidden = true;
  spawnCube();
  window.requestAnimationFrame(animateCubes);
}

startButton.addEventListener("click", startGame);
restartButton.addEventListener("click", startGame);
gameArea.addEventListener("pointerleave", endGame);
updatePersonalBestDisplay();
updateHealthDisplay();
