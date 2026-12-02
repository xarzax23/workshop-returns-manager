from unittest import TestCase

from decision import Action, Decision, Material, decide_request, decide_return


class WorkshopDecisionTests(TestCase):
    def test_limit_is_strict_when_consolidating(self):
        source = Material(active=True, available=7, workshop_limit=12)
        self.assertEqual(decide_return(source, 5), Decision(Action.WORKSHOP, 5, 12))
        self.assertEqual(decide_return(source, 6), Decision(Action.CONSOLIDATE, 6, 13))
        self.assertEqual(source.available, 7)

    def test_discard_precedes_samples_for_overlapping_thresholds(self):
        source = Material(False, 0, 0, discard_limit=4, sample_limit=7)
        self.assertEqual(decide_return(source, 4).action, Action.DISCARD)
        self.assertEqual(decide_return(source, 7).action, Action.SAMPLES)

    def test_warehouse_or_review_when_no_local_rule_applies(self):
        self.assertEqual(decide_return(Material(False, 0, 0, has_warehouse_destination=True), 8).action, Action.WAREHOUSE)
        self.assertEqual(decide_return(Material(False, 0, 0), 8).action, Action.REVIEW)

    def test_request_can_fulfill_exactly_available_stock(self):
        source = Material(True, 5, 10)
        self.assertEqual(decide_request(source, 5), Decision(Action.FULFILL, 5, 0))
        self.assertEqual(decide_request(source, 6), Decision(Action.REQUEST, 6, 5))

    def test_inactive_material_requests_go_to_warehouse(self):
        self.assertEqual(decide_request(Material(False, 9, 10), 1).action, Action.REQUEST)

    def test_invalid_movements_are_rejected(self):
        source = Material(True, 5, 10)
        for value in (0, -1, 1.5, True):
            with self.subTest(value=value), self.assertRaises(ValueError):
                decide_return(source, value)
            with self.subTest(value=value), self.assertRaises(ValueError):
                decide_request(source, value)

    def test_invalid_material_state_is_rejected(self):
        with self.assertRaises(ValueError):
            Material(True, -1, 5)
