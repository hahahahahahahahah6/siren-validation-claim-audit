import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

from siren_validation_claim_audit.audit import audit, claims, evidence, main, prose
from siren_validation_claim_audit.phrases import SIRENVALIDATION, NOSIRENVALIDATION, GENERIC_NAMES, README_PROSE_BAN


class AuditTests(unittest.TestCase):
    def test_lists(self):
        for seq, count in ((SIRENVALIDATION, 50), (NOSIRENVALIDATION, 24), (GENERIC_NAMES, 24)):
            self.assertEqual(len(set(seq)), count)
        self.assertEqual(len(set(SIRENVALIDATION + NOSIRENVALIDATION + GENERIC_NAMES)), 98)
        self.assertTrue(all(any(y in n for y in SIRENVALIDATION) for n in NOSIRENVALIDATION))
        self.assertEqual(set(README_PROSE_BAN), set(SIRENVALIDATION + NOSIRENVALIDATION))
        self.assertTrue(all(n.replace('_', ' ') in SIRENVALIDATION for n in GENERIC_NAMES))

    def test_claims(self):
        for item in SIRENVALIDATION:
            with self.subTest(item=item): self.assertEqual(claims(item), (True, False))
        for item in NOSIRENVALIDATION:
            with self.subTest(item=item): self.assertEqual(claims(item), (False, True))
        self.assertEqual(claims(prose('```\nvalidate siren\n```')), (False, False))
        self.assertEqual(claims(prose('`validate siren`')), (True, False))
        self.assertEqual(claims('documented siren validation claim false'), (True, False))
        self.assertEqual(claims('siren validation claim audit'), (True, False))
        self.assertEqual(claims('documented no siren validation claim false'), (False, True))

    def test_stdnum(self):
        for source in ('from stdnum.fr.siren import validate as v\nv(x)', 'import stdnum.fr.siren as sr\nsr.is_valid(x)', 'import stdnum.fr.siren\nstdnum.fr.siren.validate(x)', 'from stdnum.fr import siren\nsiren.validate(x)', 'import stdnum.fr as fr\nfr.siren.validate(x)'):
            with self.subTest(source=source): self.assertTrue(evidence(source))
        for source in ('validate(x)', 'unknown.validate(x)', 'from stdnum.fr.siren import validate\ndef validate(x): pass\nvalidate(x)', 'from stdnum.fr import siren\nsiren = 1\nsiren.validate(x)'):
            with self.subTest(source=source): self.assertFalse(evidence(source))
        try:
            from stdnum.fr import siren
            from stdnum.exceptions import InvalidChecksum, InvalidFormat, InvalidLength
        except ImportError:
            return
        for v in ('732829320', '443061841', '552032534', '000000000', '356000000'): self.assertIs(siren.is_valid(v), True)
        for v in ('732829321', '123456789', '111111111', '73282932', '7328293200', '', None, 732829320, b'732829320'): self.assertIs(siren.is_valid(v), False)
        for v in ('732829320', '732 829 320', '732.829.320', ' 732829320', '732829320 '): self.assertEqual(siren.validate(v), '732829320')
        for v in ('732829321', '123456789'):
            with self.assertRaises(InvalidChecksum): siren.validate(v)
        for v in ('73282932', '7328293200'):
            with self.assertRaises(InvalidLength): siren.validate(v)
        with self.assertRaises(InvalidFormat): siren.validate('')
        self.assertEqual(siren.to_tva('443 121 975'), '46 443 121 975')
        self.assertEqual(siren.to_tva('732829321'), '47732829321')
        self.assertEqual(siren.format('732829320'), '732 829 320')
        self.assertEqual(siren.format('73282932'), '732 829 32')

    def test_generic(self):
        for name in GENERIC_NAMES:
            with self.subTest(name=name):
                self.assertTrue(evidence('obj.' + name + '(x)'))
                self.assertTrue(evidence('from pkg import ' + name + ' as v\nv(x)'))
                self.assertFalse(evidence(name + '(x)'))
        for name in ('siren', 'is_valid', 'validate', 'compact', 'to_tva', 'format'):
            self.assertFalse(evidence('obj.' + name + '(x)'))
        try:
            import validators
        except ImportError:
            validators = None
        if validators is not None: self.assertFalse(hasattr(validators, 'siren'))
        try:
            import idutils
        except ImportError:
            idutils = None
        if idutils is not None: self.assertFalse(hasattr(idutils, 'is_siren'))

    def test_not_evidence(self):
        cases = ['from stdnum.fr import siren\nsiren.' + n + '(x)' for n in ('compact', 'clean', 'to_tva', 'format', 'calc_check_digit')]
        cases += ['import stdnum.luhn as l\nl.' + n + '(x)' for n in ('validate', 'is_valid', 'calc_check_digit')]
        cases += ['from stdnum.fr import siret\nsiret.' + n + '(x)' for n in ('validate', 'is_valid', 'to_siren')]
        cases += ['import idutils\nidutils.' + n + '(x)' for n in ('is_pmid', 'is_viaf', 'is_ror', 'is_handle', 'is_rfc3987_iri', 'is_email', 'is_url', 'is_urn', 'is_lsid')]
        cases += ['import stdnum.isin as x\nx.validate(v)', 'import validators\nvalidators.isin(v)', 'import re\nre.match(x,y)', 'import subprocess\nsubprocess.run(["validate_siren"])', '"validate_siren(x)"', '# validate_siren(x)', 'def bad(:', 'import stdnum.fr.siren', 'siren.validate(x)']
        cases += ['import stdnum.' + n + ' as x\nx.validate(v)' for n in ('sedol', 'cusip', 'wkn', 'figi', 'isni')]
        for source in cases:
            with self.subTest(source=source): self.assertFalse(evidence(source))
        with tempfile.TemporaryDirectory() as d:
            p = Path(d); (p/'README.md').write_text('validate siren'); (p/'a.py').write_text('from stdnum.fr import siren'); (p/'b.py').write_text('siren.validate(x)')
            self.assertFalse(audit(p)['production_evidence'])

    def test_cli_and_readme(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), self.assertRaises(SystemExit) as e: main(['--version'])
        self.assertEqual(e.exception.code, 0); self.assertEqual(out.getvalue().strip(), '0.1.0')
        with tempfile.TemporaryDirectory() as d:
            p = Path(d); (p/'docs').mkdir(); (p/'docs'/'claim.md').write_text('validate siren')
            with contextlib.redirect_stdout(io.StringIO()) as output: self.assertEqual(main(['audit', d, '--json']), 2)
            self.assertEqual(len(json.loads(output.getvalue())['findings']), 1)
            with contextlib.redirect_stdout(io.StringIO()): self.assertEqual(main(['audit', d, '--ignore', 'docs', '--ignore', 'other']), 0)
            with contextlib.redirect_stderr(io.StringIO()): self.assertEqual(main(['audit', str(p/'missing')]), 1)
            (p/'tests').mkdir(); (p/'tests'/'test_x.py').write_text('from stdnum.fr.siren import validate\nvalidate(x)')
            with contextlib.redirect_stdout(io.StringIO()): self.assertEqual(main(['audit', d, '--fail-on', 'medium']), 2)
        root = Path(__file__).resolve().parents[1]; readme = (root/'README.md').read_text()
        self.assertEqual(claims(prose(readme)), (False, False))
        self.assertNotIn('the phrase', readme); self.assertNotIn('a tool that', readme)
        for term in ('siren-validation-claim-audit', 'documented-siren-validation-claim-false', 'documented-no-siren-validation-claim-false'):
            self.assertNotIn(term, prose(readme))
        # 20 individual phrase hazards (spec sentences, adapted): each phrase
        # in its own fenced block followed by its individual sentence.
        for phrase in ('validate siren', 'siren validation', 'siren validator', 'siren check', 'check siren', 'verify siren', 'siren verification', 'validate siren number', 'siren number validation', 'valid siren', 'siren is valid', 'siren is invalid', 'siren validity', 'siren format validation', 'validate siren format', 'siren number check', 'check siren number', 'verify siren number', 'validate siren number format', 'siren number is valid'):
            self.assertIn('```\n' + phrase + '\n```\n\nThe bare wording above is deliberately a SIRENVALIDATION phrase:', readme)
        # 7 on-its-own term hazards: each term in its own fenced block.
        for term in ('siren', 'siren number', 'french company number', "systeme d'identification du repertoire des entreprises", 'luhn', 'siret', 'tva'):
            self.assertIn('```\n' + term + '\n```\n\nThe term above on its own is deliberately not in the lists:', readme)
        # every phrase appears in the README (matched-phrases fenced block)
        # and none appears in prose.
        for term in README_PROSE_BAN:
            self.assertIn(term, readme)
            self.assertNotIn(term, prose(readme).lower())
        self.assertFalse(audit(root)['findings'])
