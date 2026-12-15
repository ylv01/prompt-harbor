"""Keep dated recommendations reproducible across the December catalog refresh."""
import sys
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'skills/promptharbor/scripts'))
import harbor


class CatalogRefreshTests(unittest.TestCase):
    def setUp(self):
        self.data = harbor.load_data()
        self.day = date(2026, 12, 15)

    def test_argon_is_historical_and_carbon_requires_explicit_access(self):
        job = {'tasks': ['software.repo'], 'available_models': ['gemini-4-argon'],
               'current_model': 'gemini-4-argon', 'language': 'zh-CN'}
        past = harbor.route(job, self.data, date(2026, 10, 14))
        self.assertEqual(past['recommendations'][0]['model_id'], 'gemini-4-argon')
        self.assertEqual(past['recommendations'][0]['price_reference']['tiers'][0]['input'], 2)
        current = harbor.route(job, self.data, self.day)
        self.assertFalse(current['recommendations'])
        self.assertIn('Carbon', ' '.join(current['warnings']))
        self.assertEqual(current['switch']['action'], 'unknown')

    def test_weight_release_and_price_changes_apply_only_after_review(self):
        def by_model(day):
            state = harbor.catalog_at(self.data, day)
            harbor.validate(state)
            return {model['id']: model for model in state['models']['models']}

        old = by_model(date(2026, 11, 13))
        new = by_model(self.day)
        self.assertFalse(old['kimi-k3.1-pro']['open_weights'])
        self.assertTrue(new['kimi-k3.1-pro']['open_weights'])
        self.assertNotIn('video', old['qwen3.8-27b']['input_modalities'])
        self.assertIn('video', new['qwen3.8-27b']['input_modalities'])
        self.assertEqual(old['gemini-4-carbon']['price_reference']['valid_until'], '2026-11-30')
        self.assertEqual(new['gemini-4-carbon']['price_reference']['tiers'][0]['input'], 4)

    def test_readme_shortlist_has_separate_switch_advice(self):
        job = harbor.read_json(ROOT / 'examples/book-page.json')
        for language in ('en', 'zh-CN'):
            with self.subTest(language=language):
                result = harbor.route({**job, 'language': language}, self.data, self.day)
                choices = result['recommendations']
                self.assertEqual([c['model_id'] for c in choices],
                                 ['gpt-6.3-astra', 'claude-opus-5-5', 'gemini-4-neon'])
                self.assertEqual(result['switch']['action'], 'test_first')
                self.assertEqual([c['price_reference']['tiers'][0]['input'] for c in choices], [8, 4, 3])
                self.assertTrue(all(c['independent_tasks'] == ['software.frontend'] for c in choices))
                self.assertIn('1,993', choices[0]['reason'])
                self.assertIn('arena.ai/leaderboard/code/webdev/frontend', choices[0]['reason'])
                path = '软件开发 → 界面实现 → 前端实现' if language == 'zh-CN' else 'Software → Interfaces → Frontend implementation'
                self.assertIn(path, harbor.markdown(result, self.data))
