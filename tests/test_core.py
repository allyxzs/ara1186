
import json, pathlib, sys, unittest
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent.parent/"src"))
from loneliness_guide.core import analyze, demo
from loneliness_guide.web import PAGINA
class TestCore(unittest.TestCase):
    def test_demo(self):
        r=demo(); self.assertEqual(r["activities"],6); self.assertEqual(r["done"],2)
        self.assertEqual(r["minutes_done"],50); self.assertIn("Online book club",r["recommended"])
    def test_error(self):
        with self.assertRaises(ValueError): analyze({"activities":[]})
    def test_i18n(self):
        for k in ['"en"','"pt"','"es"','data-lang="en"','data-lang="pt"','data-lang="es"',"localStorage","ara1186-lang","Guia de Solidão","Guía contra la Soledad","Loneliness Guide"]:
            self.assertIn(k,PAGINA)
        for k in ["title","subtitle","demo","analyze","disclaimer","footer"]:
            self.assertEqual(PAGINA.count('"'+k+'":'),3,k)
    def test_readmes(self):
        root=pathlib.Path(__file__).resolve().parent.parent
        en=(root/"README.md").read_text(encoding="utf-8")
        self.assertIn("README.pt-BR.md",en); self.assertIn("README.es.md",en)
        for f in ["README.pt-BR.md","README.es.md"]:
            self.assertIn("README.md",(root/f).read_text(encoding="utf-8"))
if __name__=="__main__": unittest.main()
