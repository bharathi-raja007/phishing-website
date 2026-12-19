import unittest
from app import app,data
from features import extract
from prediction import predict,fit

class Tests(unittest.TestCase):
    def test_home(self):
        self.assertEqual(app.test_client().get('/').status_code,200)

    def test_examples(self):
        for url,label in [('https://example.org',b'Likely legitimate'),
                          ('http://verify-account-382.example.test/login',b'Likely phishing')]:
            self.assertIn(label,app.test_client().post('/',data={'url':url}).data)

    def test_bad(self):
        for url in ['','ftp://example.org','not a url','https://','https://[','example.org:99999','javascript:alert(1)']:
            self.assertEqual(app.test_client().post('/',data={'url':url}).status_code,400)

    def test_privacy(self):
        page=app.test_client().post('/',data={'url':'http://user:secret@example.org/?token=private123'})
        self.assertNotIn(b'private123',page.data)
        self.assertNotIn(b'secret',page.data)
        self.assertIn(b'User information',page.data)

    def test_features(self):
        self.assertEqual(extract('example.org')[1],extract('http://WWW.EXAMPLE.ORG/help')[1])
        self.assertTrue(extract('https://192.0.2.1')[1]['IP address as host'])
        self.assertEqual(len(extract('example.org')[1]),12)

    def test_smoothing(self):
        model=fit([({'x':True},1),({'x':False},0)])
        self.assertAlmostEqual(model[1]['probabilities']['x'],2/3)

if __name__=='__main__':
    unittest.main()
