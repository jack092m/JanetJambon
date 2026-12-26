# test_janetjambon.py
"""
Tests for JanetJambon module.
"""

import unittest
from janetjambon import JanetJambon

class TestJanetJambon(unittest.TestCase):
    """Test cases for JanetJambon class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = JanetJambon()
        self.assertIsInstance(instance, JanetJambon)
        
    def test_run_method(self):
        """Test the run method."""
        instance = JanetJambon()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
