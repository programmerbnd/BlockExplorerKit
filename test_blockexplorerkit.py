# test_blockexplorerkit.py
"""
Tests for BlockExplorerKit module.
"""

import unittest
from blockexplorerkit import BlockExplorerKit

class TestBlockExplorerKit(unittest.TestCase):
    """Test cases for BlockExplorerKit class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BlockExplorerKit()
        self.assertIsInstance(instance, BlockExplorerKit)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BlockExplorerKit()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
