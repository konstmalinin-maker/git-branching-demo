import os
import subprocess
import sys
import unittest


class PaymentFlagTest(unittest.TestCase):
    def run_payment(self, flag):
        environ = dict(os.environ)
        environ.pop("ENABLE_PAYMENT", None)
        if flag is not None:
            environ["ENABLE_PAYMENT"] = flag
        return subprocess.check_output(
            [sys.executable, "-c", "from payment import process_payment; print(process_payment(250))"],
            text=True,
            env=environ,
        ).strip()

    def test_disabled_by_default(self):
        self.assertEqual(self.run_payment(None), "Feature disabled")

    def test_disabled_when_false(self):
        self.assertEqual(self.run_payment("false"), "Feature disabled")

    def test_enabled_when_true(self):
        self.assertEqual(self.run_payment("true"), "Processing payment of 250 rubles")
