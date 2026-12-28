"""What every wall soldier's frames are made with: a pose set down, a step of the walk, a fall."""
from dataclasses import dataclass

import numpy as np

from bc_soldier_board import Board
from bc_soldier_cut import Grid, masked
from bc_soldier_legs import leg_parts
from bc_soldier_poses import breathed, on_floor

SIZE, FEET = (160, 96), (72, 92)
# a breath of stone: slow, one pixel, the head after the chest
BREATH = ((0, 0), (0, 1), (1, 1), (1, 0))


def board():
    return Board(SIZE, FEET)


@dataclass
class Soldier:
    """`belt` and `neck` as pixels over the floor; `upper` is what of the stance is no leg; `still`
    pixels ahead of his feet and further on nothing breathes."""

    poses: dict
    belt: int
    neck: int
    legs: dict
    gait: object
    upper: list
    walks: str = 'stance'
    still: int = 999

    def posed(self, name, along=0, breath=(0, 0), look='lit'):
        grid = self.poses[name].grid(look)
        if any(breath):
            grid = breathed(grid, breath, self.belt, self.neck, self.still)

        out = board()
        out.lay(grid, along)

        return out

    def above_hem(self, pixels):
        mask = masked(self.poses[self.walks].name, self.upper)

        return np.where(mask[..., 3:] > 0, pixels, 0).astype(np.uint8)

    def stride(self, frame):
        pose, out = self.poses[self.walks], board()
        for side, darker in (('far', 1), ('near', 0)):
            for grid, along, up in leg_parts(self.legs[side], self.gait, frame, side, pose.step):
                out.lay(grid, along, up, darker=darker)

        out.lay(pose.grid(keep=self.above_hem), 0, -self.gait.drop[frame])

        return out

    def idle(self):
        return [self.posed(self.walks, breath=breath) for breath in BREATH]

    def walk(self):
        return [self.stride(frame) for frame in range(8)]

    def toppled(self, degrees, name='rest', up=0):
        """Down as one stone, the way a statue falls, his lowest pixel on the floor."""
        pose = self.poses[name]
        high = max(pose.floor - pose.box[1], 1)
        grid = on_floor(pose.turned(degrees, (pose.at, pose.floor - high * 0.4), below=40))
        out = board()
        out.lay(Grid(grid.tones, grid.ahead, grid.up), 0, up)

        return out

    def fallen(self):
        lying = self.toppled(90)

        return [self.posed('hit'), self.toppled(28, 'hit'), self.toppled(52, 'hit'), self.toppled(72), lying,
                self.toppled(90, up=2), lying, lying, lying]

    def hurt(self):
        return [self.posed('hit', -2), self.posed('hit', -3), self.posed('hit', -1),
                self.posed(self.walks, breath=(1, 2))]
