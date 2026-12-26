import { GHOST_PALETTE } from '../../art/tinted-palettes.js';
import { WEAPONS } from '../../data/weapons/index.js';
import { weaponGlowOf } from '../../sim/fighters/hero-colors.js';
import { drawBody } from './body.js';
import { drawHeroFrame } from './hero-sprites.js';
import { statueInks } from './statue-inks.js';

const CRISP_FADE = 4;

// a `crisp` image stays solid until its last ticks: half-lit fire looks brown on a bright road
export function imageAlpha({ life, color, crisp }) {
  return crisp ? 0.85 * Math.min(1, life / CRISP_FADE) : ((color ? 0.5 : 0.28) * life) / 12;
}

export function drawHeroAfterimages(painter, sheet, fighter) {
  const row = WEAPONS[fighter.weapon.id].spriteRow;
  const trail = weaponGlowOf(sheet.theme, fighter.weapon.id).trail;
  for (const image of fighter.afterimages) {
    painter.alpha(imageAlpha(image));
    drawHeroFrame(painter, sheet, {
      frame: image.sprite || ['dash', 2],
      x: image.x,
      y: image.y,
      facing: image.facing,
      ...(image.statue
        ? { recolour: statueInks(sheet.heroId, image) }
        : { tint: image.color || trail }),
      row: image.row !== undefined ? image.row : row,
    });
  }

  painter.alpha(1);
}

export function drawSkeletonAfterimages(painter, fighter) {
  for (const image of fighter.afterimages) {
    painter.alpha(image.life / 22);
    const echo = { ...fighter, facing: image.facing, joints: image.joints, scarf: null };
    drawBody(painter, {
      fighter: echo,
      joints: image.joints,
      pose: image.pose,
      palette: GHOST_PALETTE,
      ghost: true,
      headStyle: fighter.palette.headStyle,
    });
  }

  painter.alpha(1);
}
