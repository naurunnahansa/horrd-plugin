"""Offline checks for the portable skill's multi-name filter."""
import runpy
import unittest
from pathlib import Path

shortlist = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                               'skills/horrd-model-fit/scripts/fit.py'))['shortlist']


def model(key, name, width, size, license_id='CC0-1.0'):
    return dict(id=key, page='https://horrd.com/asset/' + key, name=name, license=license_id,
                measurementsMm=dict(width=width, depth=1000, height=500),
                glb=dict(bytes=size), triangles=200)


DATA = dict(revision='test', models=[
    model('city', 'City bike', 600, 5000),
    model('electric', 'E-bike', 780, 3500),
    model('dock', 'City bike dock', 300, 1000),
    model('private', 'Other bike', 300, 900, 'other'),
])


class Selection(unittest.TestCase):
    def test_exact_names_and_budget(self):
        result = shortlist(DATA, ['City bike', 'E-bike', 'CITY BIKE', 'Other bike', 'ebike'],
                           dict(width=600, bytes=5000), exact=True)
        self.assertEqual(result['unmatchedNamesCC0'], ['Other bike', 'ebike'])
        self.assertEqual(result['nameMatchesCC0'], 2)
        self.assertEqual([r['name'] for r in result['results']], ['City bike'])

    def test_near_misses_are_limited_to_requested_names(self):
        result = shortlist(DATA, ['City bike', 'E-bike'], dict(width=590), exact=True)
        self.assertEqual(result['fits'], 0)
        self.assertEqual(result['singleLimitAlternatives'][0]['minimum'], 600)

    def test_keyword_mode_keeps_partial_names(self):
        result = shortlist(DATA, 'city bike', {})
        self.assertEqual(result['fits'], 2)
        self.assertNotIn('unmatchedNamesCC0', result)


if __name__ == '__main__':
    unittest.main()
