from pathlib import Path
import importlib.util,unittest,runpy,subprocess,sys,re,os
ROOT=Path(__file__).resolve().parent
os.environ['PYTHONDONTWRITEBYTECODE']='1'
os.environ['PYTHONIOENCODING']='utf-8'
sys.dont_write_bytecode=True

def load(path):
    spec=importlib.util.spec_from_file_location('lesson_'+path.stem,path)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

class Foundations(unittest.TestCase):
    def test_oop(self):
        m=load(ROOT/'02_solid/oop_co_ban.py')
        self.assertEqual(m.Dog('D').speak(),'D: Gâu')
        self.assertEqual(m.Cat('C').speak(),'C: Meo')
        self.assertEqual(m.Car(m.Engine()).start(),'Engine started')
        with self.assertRaises(TypeError): m.Animal('A')
    def test_ocp(self):
        m=load(ROOT/'02_solid/solid_1.py')
        for kind in (m.Cash,m.Card,m.Momo,m.ZaloPay):
            self.assertIn(': 10',m.Shop(kind()).checkout(10))
    def test_srp(self):
        m=load(ROOT/'02_solid/solid_2.py')
        self.assertEqual(m.Chef().cook(),'Meal ready')
        self.assertEqual(m.Cashier().charge(),'Paid')
        self.assertEqual(m.Waiter().serve(),'Meal served')
    def test_lsp(self):
        m=load(ROOT/'02_solid/solid_3.py')
        for bird in (m.Sparrow(),m.Penguin()): self.assertEqual(bird.eat(),'Eat')
        self.assertFalse(hasattr(m.Penguin(),'fly'))
        self.assertEqual(m.Sparrow().fly(),'Fly')
    def test_isp(self):
        m=load(ROOT/'02_solid/solid_4.py')
        self.assertFalse(hasattr(m.BasicPrinter(),'scan'))
        self.assertEqual(m.MultiFunctionPrinter().copy(),'Copy')
    def test_dip_di(self):
        m=load(ROOT/'02_solid/solid_5.py')
        provider=m.Claude(); service=m.ChatService(provider)
        self.assertIs(service.provider,provider)
        self.assertEqual(service.reply('Hi'),'Claude mock: Hi')
        self.assertEqual(m.ChatService(m.OpenAI()).reply('Hi'),'OpenAI mock: Hi')
    def test_clean_code(self):
        m=load(ROOT/'01_clean_code/clean_code_example.py')
        self.assertEqual(m.shipping(499),20)
        self.assertEqual(m.shipping(500),0)
        self.assertEqual(m.average([2,4]),3)
        with self.assertRaises(ValueError): m.average([])
        self.assertEqual(m.seconds_to_ms(2),2000)
    def test_layered(self):
        m=load(ROOT/'06_architecture_and_code_structure/01_n_tier.py')
        controller=m.TicketController(m.TicketService(m.TicketRepository({1:{'title':'Printer'}})))
        self.assertEqual(controller.get(1),{'status':200,'title':'Printer'})
        self.assertEqual(controller.get(2)['status'],404)
    def test_modules(self):
        m=load(ROOT/'06_architecture_and_code_structure/03_modular_monolith.py')
        result=m.SimulationModule(m.TicketModule(),m.PredictionModule()).run()
        self.assertEqual(result,2)
        self.assertEqual(m.ReportingModule().show(result),'Requests: 2')
    def test_documented_pattern_outputs(self):
        for path in sorted((ROOT/'03_design_patterns').glob('*.md')):
            with self.subTest(pattern=path.stem):
                text=path.read_text(encoding='utf-8')
                expected=re.search(r'## 8\. Output thực tế\s+```text\n(.*?)```',text,re.S).group(1)
                source=path.parent/'vi_du_python'/(path.stem+'.py')
                result=subprocess.run([sys.executable,str(source)],capture_output=True,encoding='utf-8',check=True)
                self.assertEqual(result.stdout.strip(),expected.strip())
    def test_all_example_scripts_run(self):
        for source in ROOT.glob("0[1-7]_*/**/*.py"):
            if "practice" in source.relative_to(ROOT).parts:
                continue
            if source.name in ("build_pdfs.py", "run_checks.py"):
                continue
            with self.subTest(source=str(source.relative_to(ROOT))):
                subprocess.run([sys.executable, str(source)], capture_output=True,
                               check=True, encoding="utf-8")

    def test_all_python_blocks_run(self):
        # Every fenced Python example is a complete standalone program.
        for doc in [ROOT/'README.md', *ROOT.glob('0[1-7]_*/**/*.md')]:
            if "practice" in doc.relative_to(ROOT).parts:
                continue
            for index,code in enumerate(re.findall(r'```python\n(.*?)```',doc.read_text(encoding='utf-8'),re.S)):
                with self.subTest(document=doc.name,block=index):
                    subprocess.run([sys.executable,'-c',code],capture_output=True,check=True,encoding='utf-8')

if __name__=='__main__':
    suite=unittest.defaultTestLoader.loadTestsFromTestCase(Foundations)
    for folder in ('vi_du_python','bai_tap_nang_cao'):
        for source in sorted((ROOT/'03_design_patterns'/folder).glob('*.py')):
            if source.stem.endswith("_before"):
                continue
            module=load(source)
            suite.addTests(unittest.defaultTestLoader.loadTestsFromModule(module))
    result=unittest.TextTestRunner(verbosity=2).run(suite)
    raise SystemExit(not result.wasSuccessful())
