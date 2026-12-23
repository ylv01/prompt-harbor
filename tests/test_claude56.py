"""Claude 5.6 recommendations keep exact versions, tasks and access constraints."""
import sys
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'skills/promptharbor/scripts'))
import harbor

NOW = date(2026, 12, 23)
SONNET, OPUS = 'claude-sonnet-5-6', 'claude-opus-5-6'


class Claude56Tests(unittest.TestCase):
    def setUp(self):
        self.data = harbor.load_data(as_of=NOW)

    def route(self, **options):
        job = {'tasks': ['software.repo'], 'available_models': [SONNET, OPUS], **options}
        return harbor.route(job, self.data, NOW)

    def test_pre_release_catalog_has_no_new_models_sources_or_translations(self):
        previous = harbor.catalog_at(self.data, date(2026, 12, 15))
        harbor.validate(previous)
        self.assertEqual(previous['models']['snapshot_date'], '2026-12-15')
        models = {m['id'] for m in previous['models']['models']}
        self.assertTrue({'claude-sonnet-5-5', 'claude-opus-5-5'} <= models)
        self.assertFalse({SONNET, OPUS} & models)
        self.assertFalse(any(s['id'].startswith('claude-56-') or s['id'] in {SONNET + '-api', OPUS + '-api'}
                             for s in previous['sources']['sources']))
        for table in ('models', 'evidence'):
            self.assertEqual(set(previous['locale_zh'][table]),
                             {row['id'] for row in previous[table][table]})

    def test_allowlist_preserves_each_version_and_its_own_evidence(self):
        for model in (SONNET, OPUS, 'claude-sonnet-5-5', 'claude-opus-5-5'):
            with self.subTest(model=model):
                choice, = self.route(available_models=[model])['recommendations']
                self.assertEqual(choice['model_id'], model)
                self.assertEqual({e['model_id'] for e in choice['evidence']}, {model})

    def test_image_and_software_tasks_do_not_imply_native_video_or_audio(self):
        tasks = ['software.repo', 'software.debug', 'vision.spatial']
        result = self.route(tasks=tasks, input_modalities=['text', 'image'], tools_required=True)
        self.assertCountEqual([r['model_id'] for r in result['recommendations']], [SONNET, OPUS])
        for choice in result['recommendations']:
            self.assertCountEqual(choice['direct_tasks'], tasks)
            self.assertTrue(any('BenchCAD' in e['measurement']['benchmark']
                                for e in choice['evidence'] if e['measurement']))
        for modality in ('audio', 'video'):
            with self.subTest(modality=modality):
                blocked = self.route(input_modalities=['text', modality])
                self.assertFalse(blocked['recommendations'])
                reasons = {e['model_id']: e['reasons'] for e in blocked['excluded']}
                for model in (SONNET, OPUS):
                    self.assertIn('input_modality_not_verified', reasons[model])

    def test_full_context_rates_and_independent_budget_caps(self):
        result = self.route(context_tokens=1_000_000, max_input_price=4, max_output_price=20)
        rates = {}
        for choice in result['recommendations']:
            tier, = choice['price_reference']['tiers']
            rates[choice['model_id']] = tier['input'], tier['output']
        self.assertEqual(rates, {SONNET: (2, 10), OPUS: (4, 20)})
        for cap in ({'max_input_price': 2}, {'max_output_price': 10}):
            with self.subTest(cap=cap):
                limited = self.route(context_tokens=1_000_000, **cap)
                self.assertEqual([r['model_id'] for r in limited['recommendations']], [SONNET])
        self.assertFalse(self.route(context_tokens=1_000_001)['recommendations'])

    def test_reason_uses_a_shared_measurement_only_when_a_peer_is_eligible(self):
        for language in ('en', 'zh-CN'):
            with self.subTest(language=language):
                choices = self.route(language=language)['recommendations']
                self.assertEqual([r['model_id'] for r in choices], [OPUS, SONNET])
                for choice in choices:
                    self.assertIn('cognition.com/frontiercode', choice['reason'])
                    self.assertTrue(any(e['measurement']['benchmark'] == 'Senior SWE-Bench'
                                        for e in choice['evidence'] if e['measurement']))
                solo, = self.route(language=language, max_output_price=10)['recommendations']
                self.assertEqual(solo['model_id'], SONNET)
                self.assertIn('snorkel.ai/', solo['reason'])

    def test_web_implementation_uses_functional_evidence_in_both_languages(self):
        job = harbor.read_json(ROOT / 'examples/claude56-web.json')
        for language in ('en', 'zh-CN'):
            result = harbor.route({**job, 'language': language}, self.data, NOW)
            first, second = result['recommendations']
            self.assertEqual((first['model_id'], second['model_id']), (SONNET, OPUS))
            self.assertIn('83.29%', first['reason'])
            self.assertIn('80.47%', second['reason'])
            self.assertIn('Vibe Code Bench', first['reason'])
            if language == 'zh-CN':
                self.assertIn('黑屏', harbor.markdown(result, self.data))

    def test_community_feedback_stays_specific_to_model_and_task(self):
        report = harbor.community_report(self.data, NOW)
        signals = {m['model_id']: {t['task']: t for t in m['tasks']} for m in report['models']}
        for model in (SONNET, OPUS):
            self.assertGreater(signals[model]['software.frontend']['origin_count'], 0)
        self.assertLess(signals[SONNET]['data.analysis']['signal'], 0)
        self.assertGreater(signals[OPUS]['data.analysis']['signal'], 0)
