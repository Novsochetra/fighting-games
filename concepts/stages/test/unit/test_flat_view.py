import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from flat_view import FLAT, NO_TOPS, flat_view, is_weak  # noqa: E402

CRATE = 'pixel art sheet of separate game sprites, straight side view, two rows: a crate'
TOWER = 'pixel art side-scrolling game set piece sprite, straight side view, one brick tower'


class FlatViewTest(unittest.TestCase):
    def test_a_prop_says_that_no_top_shows(self):
        self.assertEqual(
            flat_view('pd-breakables-crates', CRATE),
            f'pixel art sheet of separate game sprites, straight side view at eye level, {NO_TOPS}, two rows: a crate',
        )

    def test_a_building_and_a_background_layer_keep_their_roofs(self):
        layer = 'pixel art side-scrolling game middle background layer, straight side view, five houses'

        for name, text in (('sp-tower-fig', TOWER), ('pd-village-mid', layer)):
            painted = flat_view(name, text)

            self.assertIn(FLAT, painted)
            self.assertNotIn(NO_TOPS, painted)

    def test_a_set_piece_that_is_walked_on_shows_no_top(self):
        self.assertIn(NO_TOPS, flat_view('sp-tower-bridge', TOWER))
        self.assertIn(NO_TOPS, flat_view('sp-tower-bridge-b', TOWER))

    def test_what_is_turned_on_purpose_or_has_no_top_is_left_alone(self):
        for name in ('pd-door-end', 'pd-boss-b', 'pd-fx-debris', 'pd-fields-far', 'pd-village-front', 'np-balaha'):
            self.assertEqual(flat_view(name, CRATE), CRATE, name)

        body = 'pixel art game character sprite, straight side view, a raider'
        self.assertEqual(flat_view('pd-diver', body), body)

    def test_a_second_pass_adds_nothing(self):
        once = flat_view('pd-breakables-crates', CRATE)

        self.assertEqual(flat_view('pd-breakables-crates', once), once)

    def test_only_the_first_view_changes_and_front_stays_front(self):
        text = 'pixel art sheet of separate game sprites, straight front view at eye level, a frame, straight side view'
        painted = flat_view('bc-cut-frame', text)

        self.assertIn(f'straight front view at eye level, {NO_TOPS}, a frame', painted)
        self.assertTrue(painted.endswith('a frame, straight side view'))

    def test_a_prompt_that_names_no_view_stays_weak(self):
        text = 'pixel art sheet of separate game sprites, a crate'

        self.assertEqual(flat_view('pd-breakables-crates', text), text)
        self.assertTrue(is_weak('pd-breakables-crates', text))


if __name__ == '__main__':
    unittest.main()
