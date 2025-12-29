import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

class TestBugBisectAgent(unittest.TestCase):
    def test_imports(self):
        import bug_bisect_agent
        self.assertTrue(hasattr(bug_bisect_agent, 'load_git_log'))
        self.assertTrue(hasattr(bug_bisect_agent, 'locate_bug'))

if __name__ == '__main__':
    unittest.main()
