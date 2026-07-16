import subprocess,sys,unittest
class T(unittest.TestCase):
 def test_change(self):
  r=subprocess.run([sys.executable,'text_normalize.py','-'],input='Cafe\u0301  \n',text=True,capture_output=True);self.assertEqual((r.returncode,r.stdout),(1,'Café\n'))
if __name__=='__main__':unittest.main()
