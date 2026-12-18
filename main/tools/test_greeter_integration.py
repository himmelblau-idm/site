import contextlib
import unittest
from unittest import mock
from test_install_endpoint import installer, load_worker_module
from embed_greeter_browser import embedded_source


class GreeterIntegrationTests(unittest.TestCase):
    def test_embedded_source_matches_preparer(self):
        from test_install_endpoint import INSTALL_PATH
        self.assertIn(embedded_source(), INSTALL_PATH.read_text())

    def test_preparation_precedes_final_install_in_both_execution_paths(self):
        for module in [installer, load_worker_module()]:
            for manager in ['apt', 'dnf', 'zypper', 'rpm-ostree']:
                with self.subTest(module=module.__name__, manager=manager), contextlib.ExitStack() as stack:
                    events = []
                    stack.enter_context(mock.patch.object(module, 'ensure_package_prerequisites'))
                    stack.enter_context(mock.patch.object(module, 'sudo_prefix', return_value=[], create=True))
                    preparation = stack.enter_context(mock.patch.object(module, 'prepare_greeter_browser', side_effect=lambda *a: events.append('prepare')))
                    stack.enter_context(mock.patch.object(module, 'run', side_effect=lambda *a, **k: events.append('install')))
                    packages = ['himmelblau', 'himmelblau-qr-greeter']
                    module.install_packages('subscription', 'ubuntu24.04', object(), packages, [], manager=manager)
                    self.assertEqual(events, ['prepare', 'install'])
                    self.assertEqual(preparation.call_args[0][:3], (packages, manager, 'ubuntu24.04'))


if __name__ == '__main__':
    unittest.main()
