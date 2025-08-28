import unittest
import unit_test_function

class UnitTextTextCap(unittest.TestCase):
    def test1_one_word(self):
        text = "python"
        result = unit_test_function.text_cap(text)
        self.assertEqual(result, 'Python')

    def test2_two_words(self):
        text = "srini Vasan"
        result = unit_test_function.text_cap(text)
        self.assertEqual(result, 'Srini Vasan')



if __name__ == '__main__':
    unittest.main()