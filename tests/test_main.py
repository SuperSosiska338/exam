import unittest
from main import shuffle


class Tests(unittest.TestCase):
    def test_main(self): 
        data = [1,2,3,4]
        out = shuffle(data)
      
        self.assertCountEqual(out[0], data)


