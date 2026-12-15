"""GPT-6.3 Astra routes only with verified inputs and exact model access."""
import sys
import unittest
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'skills/promptharbor/scripts'))
import harbor


ASTRA = 'gpt-6.3-astra'
PREDECESSOR = 'gpt-6.2-astra'
NOW = date(2026, 12, 14)


class AstraDecemberTests(unittest.TestCase):
    def setUp(self):
        self.data = harbor.load_data(as_of=NOW)

    def route(self, model=ASTRA, *, today=NOW, **options):
        job = {'tasks': ['data.analysis'], 'available_models': [model], **options}
        return harbor.route(job, self.data, today)

    def assert_exclusion(self, result, model, reason):
        self.assertFalse(result['recommendations'])
        record = next(row for row in result['excluded'] if row['model_id'] == model)
        self.assertIn(reason, record['reasons'])

    def test_each_astra_requires_its_exact_model_and_current_metadata(self):
        for model in (ASTRA, PREDECESSOR):
            with self.subTest(model=model):
                choices = self.route(model)['recommendations']
                self.assertEqual([row['model_id'] for row in choices], [model])
        historical = self.route(today=date(2026, 12, 10))
        self.assert_exclusion(historical, ASTRA, 'metadata_needs_refresh')

    def test_native_audio_and_tool_processed_video_have_distinct_eligibility(self):
        audio = self.route(tasks=['audio.understand'], tools_required=True)
        self.assertEqual([row['model_id'] for row in audio['recommendations']], [ASTRA])
        self.assert_exclusion(self.route(PREDECESSOR, tasks=['audio.understand']),
                              PREDECESSOR, 'input_modality_not_verified')
        video = self.route(tasks=['vision.video'], tools_required=True)
        self.assert_exclusion(video, ASTRA, 'input_modality_not_verified')

    def test_standard_price_boundary_and_maximum_input(self):
        for tokens, rates in ((272_000, (8, 40)), (272_001, (16, 60)), (922_000, (16, 60))):
            with self.subTest(tokens=tokens):
                choice, = self.route(context_tokens=tokens)['recommendations']
                tier, = choice['price_reference']['tiers']
                self.assertEqual((tier['input'], tier['output']), rates)
        self.assert_exclusion(self.route(context_tokens=922_001), ASTRA,
                              'context_too_small_or_unknown')
