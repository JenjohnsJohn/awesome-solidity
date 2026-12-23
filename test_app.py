import unittest, app
class Tests(unittest.TestCase):
    def test_effect_precedes_interaction(self):
        calls=[]
        result=app.withdraw({"alice":500},"alice",200,lambda a,v:calls.append((a,v)))
        self.assertEqual(result["alice"],300);self.assertEqual(calls,[("alice",200)])
        with self.assertRaises(ValueError):app.withdraw({"alice":100},"alice",200,lambda *_:None)
if __name__=="__main__":unittest.main()
