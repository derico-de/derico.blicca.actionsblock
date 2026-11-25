"""Pytest configuration for derico.blicca.actionsblock tests."""

from pytest_plone import fixtures_factory

from derico.blicca.actionsblock.testing import FUNCTIONAL_TESTING
from derico.blicca.actionsblock.testing import INTEGRATION_TESTING


# keep_session=False: the default keeps both layers up for the whole session,
# and their ZCML and profile would then leak into the browser test's layer,
# which stacks on its own base and must install the add-on itself.
globals().update(
    fixtures_factory(
        (
            (INTEGRATION_TESTING, "integration"),
            (FUNCTIONAL_TESTING, "functional"),
        ),
        keep_session=False,
    )
)
