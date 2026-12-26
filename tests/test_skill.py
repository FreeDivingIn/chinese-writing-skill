import importlib.util
import re
import json
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('prose_stats',ROOT/'scripts/prose_stats.py')
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
class TestSkill(unittest.TestCase):
    def test_routes(self):
        refs=set(re.findall(r'`(references/[^`]+\.md)`',(ROOT/'SKILL.md').read_text()))
        self.assertEqual(len(refs),8)
        text=(ROOT/'SKILL.md').read_text()
        self.assertIn('## 核心写作原则（中文知识正文）',text)
        self.assertIn('困惑 → 本质 → 判据',text)
        self.assertNotIn('references/zhihu-sharing.md',text)
        for ref in refs:
            self.assertTrue((ROOT/ref).is_file(),ref)
    def test_markdown(self):
        result=m.stats('---\nname: 测试\n---\n# 标题\n正文。\n```python\n不是事实而是代码\n```\n> 引文')
        self.assertEqual(result['han_characters'],2)
        self.assertEqual(result['review_candidates'],[])
    def test_duplicates(self):
        result=m.stats('真正重要的是测试。\n\n真正重要的是测试。')
        self.assertEqual(result['duplicate_paragraphs'][0]['lines'],[1,3])
        self.assertEqual(len(result['review_candidates']),2)
    def test_real_contrast_not_score(self):
        r=m.stats('这不是结果，而是任务编号。')
        self.assertEqual(len(r['review_candidates']),1)
        self.assertNotIn('score',r)
    def test_empty(self):
        self.assertEqual(m.stats('')['sentence_han_lengths']['max'],0)
    def test_eval_cases(self):
        cases=[json.loads(s) for s in (ROOT/'evals/cases.jsonl').read_text().splitlines()]
        self.assertEqual(len({c['id'] for c in cases}),len(cases))
if __name__=='__main__': unittest.main()
