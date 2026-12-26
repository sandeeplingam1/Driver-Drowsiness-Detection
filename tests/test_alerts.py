import unittest
from unittest.mock import patch

from src.alerts import AlertSystem


class TestAlertSystem(unittest.TestCase):
    @patch("src.alerts.pygame.mixer.init")
    @patch("src.alerts.os.path.exists", return_value=False)
    def test_missing_alarm_file_is_handled(self, _exists, _init):
        system = AlertSystem("missing.wav")
        self.assertIsNone(system.sound)
        system.play_alarm()

    @patch("src.alerts.pygame.mixer.init")
    @patch("src.alerts.os.path.exists", return_value=True)
    @patch("src.alerts.pygame.mixer.Sound")
    @patch("src.alerts.time.time", side_effect=[10, 11, 13])
    def test_alarm_cooldown(self, _clock, sound, _exists, _init):
        system = AlertSystem("synthetic.wav")
        system.play_alarm()
        system.play_alarm()
        system.play_alarm()
        self.assertEqual(sound.return_value.play.call_count, 2)
