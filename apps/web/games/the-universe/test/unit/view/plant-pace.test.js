import { describe, expect, it } from 'vitest';
import { PLANT_BUDGET, plantPace } from '../../../src/view/plant-pace.js';

describe('how often new plants are asked for', () => {
  it('is every few steps on foot', () => {
    expect(plantPace(0, 15).apart).toBeCloseTo(15.2);
  });

  it('is less often high up, but never past the ring of trees', () => {
    expect(plantPace(200, 15).apart).toBeGreaterThan(60);
    expect(plantPace(5000, 15).apart).toBeLessThan(80);
  });

  it('leaves out the grass only where nobody can see it', () => {
    expect(plantPace(30, 15).hasGrass).toBe(true);
    expect(plantPace(200, 15).hasGrass).toBe(false);
  });

  it('takes a small part of a frame', () => {
    expect(PLANT_BUDGET).toBeLessThan(1000 / 60 / 4);
  });
});
