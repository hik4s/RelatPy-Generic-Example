import unittest
from tools.auditar_publicacao import is_allowed_public_example


class PublicationAuditTests(unittest.TestCase):
    def test_exact_sanitized_marker_is_not_a_real_credential(self):
        self.assertTrue(is_allowed_public_example('Possível segredo', 'senha = "' + '#&$&@&$&#@&'))
        self.assertTrue(is_allowed_public_example('Possível segredo', ('sen' + 'ha:' + '\n\n  "') + '#&$&@&$&#@&'))

    def test_unknown_secret_and_modified_marker_remain_flagged(self):
        for value in ['demonstration-only-value', '#&$&@&$&#@&' + '-suffix', 'prefix-' + '#&$&@&$&#@&']:
            self.assertFalse(is_allowed_public_example('Possível segredo', 'senha = "' + value))

    def test_only_the_documented_fictional_email_is_allowed(self):
        self.assertTrue(is_allowed_public_example('E-mail', 'usuario' + '@example.com'))
        self.assertFalse(is_allowed_public_example('E-mail', 'another' + '@example.com'))

    def test_other_finding_types_cannot_be_suppressed_by_a_marker(self):
        self.assertFalse(is_allowed_public_example('Caminho UNC', '#&$&@&$&#@&'))
