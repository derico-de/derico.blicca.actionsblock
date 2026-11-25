"""Browser test: the Actions block is installed in the Aurora editor.

Runs on a Plone started by the layer; `invoke e2e` sets AURORA_E2E_SMOKE=1.
"""

from pathlib import Path

from plone.blicca.auroraeditor import e2e

from derico.blicca.actionsblock.testing import E2E_TESTING


class TestBrowser(e2e.BrowserScriptTestCase):
    layer = E2E_TESTING
    # tests/ -> actionsblock -> blicca -> derico -> src -> checkout
    e2e_dir = Path(__file__).parents[5] / "e2e"

    def test_installed_blocks(self):
        self.run_script("installed-blocks.e2e.js", expect_blocks=("actions",))
