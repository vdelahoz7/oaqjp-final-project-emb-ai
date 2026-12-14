"""Pruebas unitarias de la función emotion_detector."""
import unittest

from EmotionDetection import emotion_detector


class TestEmotionDetection(unittest.TestCase):
    """Comprueba la emoción dominante de cada frase."""

    def check_dominant(self, text, expected):
        """Compara la emoción dominante de text con expected."""
        self.assertEqual(emotion_detector(text)["dominant_emotion"], expected)

    def test_joy(self):
        """Frase de alegría."""
        self.check_dominant("I am glad this happened", "joy")

    def test_anger(self):
        """Frase de enojo."""
        self.check_dominant("I am really mad about this", "anger")

    def test_disgust(self):
        """Frase de disgusto."""
        self.check_dominant("I feel disgusted just hearing about this", "disgust")

    def test_sadness(self):
        """Frase de tristeza."""
        self.check_dominant("I am so sad about this", "sadness")

    def test_fear(self):
        """Frase de miedo."""
        self.check_dominant("I am really afraid that this will happen", "fear")


if __name__ == "__main__":
    unittest.main()
