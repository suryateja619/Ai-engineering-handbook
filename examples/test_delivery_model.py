import unittest
from delivery_model import EXAMPLES, mean_absolute_error, predict, train


class DeliveryModelTests(unittest.TestCase):
    def test_training_fits_examples(self):
        weights = train(EXAMPLES)
        self.assertEqual(weights, (10, 5))
        self.assertEqual(mean_absolute_error(*weights, EXAMPLES), 0)

    def test_widget_initial_mean_absolute_error(self):
        self.assertEqual(mean_absolute_error(2, 2, EXAMPLES), 17)

    def test_inference_uses_fixed_weights(self):
        weights = train(EXAMPLES)
        self.assertEqual(predict(*weights, 6), 40)
        self.assertEqual(predict(*weights, 2), 20)
        self.assertEqual(weights, (10, 5))

    def test_empty_training_data_rejected(self):
        with self.assertRaises(ValueError):
            train([])


if __name__ == "__main__":
    unittest.main()
