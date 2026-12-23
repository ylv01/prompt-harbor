"""Public access, quoted rates and model-specific evidence on the December 23 snapshot."""
import json
import shutil
import sys
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'skills/promptharbor/scripts'))
import harbor
import price
import project

NOW = date(2026, 12, 23)
KIMI, HELIUM, GLM = 'kimi-k3.2-flash', 'gemini-helium', 'glm-5.4'
MAX, SMALL = 'qwen4-max', 'qwen4-35b-a3b'
ADDITIONS = {KIMI, HELIUM, GLM, MAX, SMALL}


class PublicModelTests(unittest.TestCase):
    def setUp(self):
        self.data = harbor.load_data(as_of=NOW)
        self.job = harbor.read_json(ROOT / 'examples/public-models.json')
        self.models = {m['id']: m for m in self.data['models']['models']}

    def route(self, **overrides):
        return harbor.route({**self.job, **overrides}, self.data, NOW)

    def test_access_changes_the_shortlist_and_switch_advice(self):
        for lang, notice in [('zh-CN', '公共 API 尚未开放'), ('en', 'API not publicly available')]:
            with self.subTest(lang=lang):
                api = self.route(language=lang)
                self.assertEqual([r['model_id'] for r in api['recommendations']], [HELIUM, MAX, GLM])
                self.assertEqual(api['switch']['action'], 'consider_switch')
                self.assertIn(notice, api['switch']['reason'])
                self.assertNotIn(KIMI, {c['model_id'] for c in api['candidates']})
                interactive = self.route(language=lang, api_required=False, tools_required=True)
                first = interactive['recommendations'][0]
                self.assertEqual(first['model_id'], KIMI)
                self.assertEqual(first['resources']['access'], 'client_only')
                self.assertEqual(interactive['switch']['action'], 'stay')
                self.assertIn(notice, harbor.markdown(interactive, self.data))
                self.assertEqual(first['price_reference']['status'], 'unavailable')
                self.assertEqual(first['price_reference']['tiers'], [])
                self.assertFalse(first['resources']['price_applies'])

    def test_announced_rate_cannot_pass_a_cap_or_win_on_cost(self):
        for side in ('input', 'output'):
            result = self.route(api_required=False, available_models=[KIMI], **{f'max_{side}_price': 1000})
            self.assertFalse(result['recommendations'])
            excluded = next(x for x in result['excluded'] if x['model_id'] == KIMI)
            self.assertIn(f'{side}_price_unknown_for_request', excluded['reasons'])
        self.assertNotIn('price_unknown', self.route(max_input_price=2)['switch']['reason'])
        result = self.route(api_required=False, priority='cost', available_models=[KIMI, HELIUM])
        self.assertIsNone(result['primary'])
        self.assertEqual(result['decision'], 'shortlist')
        self.assertTrue(result['warnings'])

    def test_expired_or_unverified_notice_hides_announced_price(self):
        model, policy = self.models[KIMI], self.data['policy']
        sources = {s['id']: s for s in self.data['sources']['sources']}
        last = NOW + timedelta(days=policy['metadata_max_age_days'])
        after = last + timedelta(days=1)
        self.assertFalse(price.price_refresh_due(model, policy, last))
        self.assertTrue(price.price_refresh_due(model, policy, after))
        self.assertIn('$0.30', price.price_reference(model, sources, policy, last)['text'])
        for table, day in [(sources, after), ({}, NOW)]:
            result = price.price_reference(model, table, policy, day)
            self.assertEqual(result['status'], 'unknown')
            self.assertIsNone(result['note'])
            self.assertNotIn('$', result['text'])

    def test_only_verified_weights_and_modalities_qualify(self):
        local = self.route(api_required=False, open_weights_only=True)
        self.assertEqual([r['model_id'] for r in local['candidates']], [SMALL])
        audio = self.route(api_required=False, input_modalities=['text', 'audio'])
        self.assertEqual([r['model_id'] for r in audio['candidates']], [HELIUM])
        video = self.route(api_required=False, tasks=['vision.video'], input_modalities=['video'])
        self.assertEqual({r['model_id'] for r in video['candidates']}, ADDITIONS)

    def test_qwen_thinking_input_price_boundaries(self):
        for model, limit, rate in [(MAX, 983616, 1.5), (SMALL, 983000, 0.06)]:
            with self.subTest(model=model):
                job = {'available_models': [model], 'max_input_price': rate}
                choice, = self.route(context_tokens=limit, **job)['recommendations']
                self.assertEqual(choice['price_reference']['tiers'][0]['input'], rate)
                self.assertFalse(self.route(context_tokens=limit + 1, **job)['recommendations'])

    def test_reference_design_and_general_frontend_have_distinct_measurements(self):
        general = self.route(api_required=False)
        reference = self.route(api_required=False, tasks=['software.frontend.fidelity'])
        self.assertEqual((general['primary'], reference['primary']), (KIMI, HELIUM))
        for result, task in [(general, 'software.frontend'), (reference, 'software.frontend.fidelity')]:
            self.assertEqual({c['model_id'] for c in result['candidates']}, ADDITIONS)
            for c in result['candidates']:
                measurements = [e for e in c['evidence'] if e['measurement']
                                and e['measurement']['benchmark'] == 'WebDev Arena']
                self.assertEqual(len(measurements), 1)
                self.assertIn(task, measurements[0]['direct_tasks'])

    def test_community_reports_and_history_stay_version_specific(self):
        report = harbor.community_report(self.data, NOW)
        rated = {m['model_id'] for m in report['models'] if any(t['origin_count'] for t in m['tasks'])}
        self.assertTrue(ADDITIONS <= rated)
        prior = harbor.catalog_at(self.data, NOW - timedelta(days=1))
        harbor.validate(prior)
        self.assertEqual(prior['models']['snapshot_date'], '2026-12-15')
        self.assertFalse((ADDITIONS | {'claude-sonnet-5-6', 'claude-opus-5-6'}) & set(prior['locale_zh']['models']))
        self.assertFalse(any(e['model_id'] in ADDITIONS for e in prior['evidence']['evidence']))

    def test_inconsistent_access_flags_fail_validation(self):
        with self.assertRaisesRegex(ValueError, 'api_required'):
            self.route(api_required='false')
        self.models[HELIUM]['client_only'] = True
        with self.assertRaisesRegex(ValueError, 'Client-only'):
            harbor.validate(self.data)

    def test_project_api_requirement_cannot_be_bypassed_by_baseline_or_task(self):
        example = ROOT / 'examples/library-system'
        spec = harbor.read_json(example / 'project.json')
        spec['tasks'] = spec['tasks'][:1]
        spec['constraints'] = {'current_model': KIMI, 'available_models': [KIMI], 'api_required': True}
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            shutil.copytree(example / 'contracts', root / 'contracts')
            path = root / 'project.json'
            for mode, expected in [('api', None), ('client', KIMI)]:
                spec['constraints']['api_required'] = mode == 'api'
                path.write_text(json.dumps(spec), encoding='utf-8')
                manifest = project.compile_project(path, root / mode, NOW)
                self.assertEqual(manifest['assignments'][0]['model'], expected)
                plan = (root / mode / 'PLAN.md').read_text(encoding='utf-8')
                if expected:
                    self.assertIn('公共 API 尚未开放', plan)
                else:
                    self.assertNotIn(KIMI, plan)
        spec['constraints']['api_required'] = True
        spec['tasks'][0]['job']['api_required'] = False
        with self.assertRaisesRegex(ValueError, 'api_required'):
            project.validate_project(spec, self.data)
