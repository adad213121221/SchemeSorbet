# test_schemesorbet.py
"""
Tests for SchemeSorbet module.
"""

import unittest
from schemesorbet import SchemeSorbet

class TestSchemeSorbet(unittest.TestCase):
    """Test cases for SchemeSorbet class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = SchemeSorbet()
        self.assertIsInstance(instance, SchemeSorbet)
        
    def test_run_method(self):
        """Test the run method."""
        instance = SchemeSorbet()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
