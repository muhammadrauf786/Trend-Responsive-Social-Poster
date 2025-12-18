import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

class TestSocialAgent(unittest.TestCase):
    def test_imports(self):
        import social_agent
        self.assertTrue(hasattr(social_agent, 'load_trends'))
        self.assertTrue(hasattr(social_agent, 'generate_social_post'))

if __name__ == '__main__':
    unittest.main()
