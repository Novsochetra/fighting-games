import { RENDER_SCALE, VIEW_WIDTH } from '../../config.js';
import { PLATFORM_SPRITES } from '../../data/platform-sprites.js';
import { groundAt } from '../../sim/stage/terrain.js';

const DIRECTORY = 'assets/sprites/platforms/';

export function loadPlatformSprites({ createImage, baseUrl }) {
  const sheets = { images: {}, ready: {} };
  for (const [kind, sprite] of Object.entries(PLATFORM_SPRITES)) {
    const image = createImage();
    image.onload = () => {
      sheets.ready[kind] = true;
    };
    image.src = `${baseUrl}${DIRECTORY}${sprite.file}`;
    sheets.images[kind] = image;
  }

  return sheets;
}

export function legTopOf(platform, { image, sprite }) {
  return platform.y + (image.height - sprite.topY) / RENDER_SCALE;
}

export function legLength(platform, { terrain, legX, legTop }) {
  return groundAt(terrain, platform.x + legX) - (platform.legsUp ?? 0) - legTop;
}

// each half of the deck's last row is stretched down to the ground under its own leg, or to as far
// over it as the deck says (`legsUp`)
function drawLegs(context, { image, platform, sprite, terrain }) {
  const half = image.width / 2;
  const legTop = legTopOf(platform, { image, sprite });
  sprite.legs.forEach((legX, side) => {
    const length = legLength(platform, { terrain, legX, legTop });
    if (length > 0) {
      const destination = platform.x + (side * half) / RENDER_SCALE;
      context.drawImage(
        image,
        side * half,
        image.height - 1,
        half,
        1,
        destination,
        legTop,
        half / RENDER_SCALE,
        length,
      );
    }
  });
}

// where the ground under a leg is higher than the picture's own leg is long, that half of the
// picture stops at the ground, as a leg must not run on down over the road
function buriedRows(platform, { image, sprite, terrain }) {
  const legTop = legTopOf(platform, { image, sprite });

  return sprite.legs.map(
    (legX) => Math.max(0, -legLength(platform, { terrain, legX, legTop })) * RENDER_SCALE,
  );
}

function drawHalves(context, { image, platform, top, buried }) {
  const half = image.width / 2;
  buried.forEach((rows, side) => {
    const height = image.height - rows;
    context.drawImage(
      image,
      side * half,
      0,
      half,
      height,
      platform.x + (side * half) / RENDER_SCALE,
      top,
      half / RENDER_SCALE,
      height / RENDER_SCALE,
    );
  });
}

function drawPlatform(context, { image, platform, sprite, terrain }) {
  drawLegs(context, { image, platform, sprite, terrain });

  const top = Math.round(platform.y - sprite.topY / RENDER_SCALE);
  const buried = buriedRows(platform, { image, sprite, terrain });
  if (buried.some((rows) => rows > 0)) {
    drawHalves(context, { image, platform, top, buried });
    return;
  }

  context.drawImage(
    image,
    platform.x,
    top,
    image.width / RENDER_SCALE,
    image.height / RENDER_SCALE,
  );
}

export function drawPlatforms(painter, { cameraX, terrain, sheets }) {
  for (const platform of terrain.platforms) {
    const sprite = PLATFORM_SPRITES[platform.kind];
    const onScreen = platform.x + platform.width > cameraX && platform.x < cameraX + VIEW_WIDTH;
    if (onScreen && sheets.ready[platform.kind]) {
      const image = sheets.images[platform.kind];
      drawPlatform(painter.context, { image, platform, sprite, terrain });
    }
  }
}
