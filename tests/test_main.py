import unittest
from unittest.mock import patch, MagicMock
from utils.controller import MonitorController

class TestMonitorController(unittest.TestCase):
    def setUp(self):
        """Reset controller state before each test"""
        MonitorController.active = False

    def test_start_monitoring(self):
        """Test that monitoring can be started"""
        MonitorController.start()
        self.assertTrue(MonitorController.is_active())

    def test_pause_monitoring(self):
        """Test that monitoring can be paused"""
        MonitorController.start()
        MonitorController.pause()
        self.assertFalse(MonitorController.is_active())

    def test_is_active_returns_false_initially(self):
        """Test that monitoring is inactive by default"""
        self.assertFalse(MonitorController.is_active())

if __name__ == '__main__':
    unittest.main()