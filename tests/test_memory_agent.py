import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

class TestMemoryAgent(unittest.TestCase):
    def test_imports(self):
        import memory_agent
        self.assertTrue(hasattr(memory_agent, 'load_memory'))
        self.assertTrue(hasattr(memory_agent, 'save_memory'))
        self.assertTrue(hasattr(memory_agent, 'learn_fact'))
        self.assertTrue(hasattr(memory_agent, 'ask_question'))

if __name__ == '__main__':
    unittest.main()
