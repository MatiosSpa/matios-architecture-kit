import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import validate
class RepositoryTests(unittest.TestCase):
    def test_distribution(self):
        validate.main()
if __name__=='__main__': unittest.main()
