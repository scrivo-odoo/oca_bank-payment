# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
"""Smoke: a full collection cycle must produce a pain.008.001.03 file.

The generated XML is dumped between LV_SMOKE_PAIN008 markers so the run log
carries the artifact itself. Schema validation is not duplicated here: it
already runs inside generation (``finalize_sepa_file_creation`` calls
``_validate_xml`` against the module's XSD in account_banking_pain_base),
so a file that reaches this dump has passed the schema.
"""

from .test_sdd import TestSDDBase


class TestLvSmokePain008(TestSDDBase):
    def test_smoke_pain_008_001_03(self):
        self.payment_mode.payment_method_id.pain_version = "pain.008.001.03"
        self.check_sdd()
        orders = self.payment_order_model.search(
            [("payment_mode_id", "=", self.payment_mode.id)]
        )
        self.assertEqual(len(orders), 1)
        attachments = self.attachment_model.search(
            [
                ("res_model", "=", "account.payment.order"),
                ("res_id", "=", orders.id),
            ]
        )
        self.assertEqual(len(attachments), 1)
        print("LV_SMOKE_PAIN008_BEGIN")
        print(attachments.raw.content.decode())
        print("LV_SMOKE_PAIN008_END")
