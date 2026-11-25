"""Testing setup for derico.blicca.actionsblock."""

import os

import plone.app.theming
import plone.restapi
from plone.app.testing import FunctionalTesting
from plone.app.testing import IntegrationTesting
from plone.app.testing import PloneSandboxLayer
from plone.app.testing import SITE_OWNER_NAME
from plone.app.testing import SITE_OWNER_PASSWORD
from plone.blicca.auroraeditor.testing import PLONE_BLICCA_AURORAEDITOR_BROWSER_FIXTURE
from plone.testing.zope import WSGI_SERVER_FIXTURE

import derico.blicca.actionsblock


class DericoBliccaActionsblockLayer(PloneSandboxLayer):
    """Custom testing layer for derico.blicca.actionsblock."""

    def setUpZope(self, app, configurationContext):
        """Set up Zope."""
        # Compile .po -> .mo so add-on translations load during tests.
        os.environ.setdefault("zope_i18n_compile_mo_files", "true")
        self.loadZCML(package=plone.app.theming)
        self.loadZCML(package=plone.restapi)
        self.loadZCML(package=derico.blicca.actionsblock)

    def setUpPloneSite(self, portal):
        """Set up Plone site."""
        self.applyProfile(portal, "derico.blicca.actionsblock:default")


FIXTURE = DericoBliccaActionsblockLayer()

INTEGRATION_TESTING = IntegrationTesting(
    bases=(FIXTURE,),
    name="DericoBliccaActionsblockLayer:IntegrationTesting",
)

FUNCTIONAL_TESTING = FunctionalTesting(
    bases=(FIXTURE,),
    name="DericoBliccaActionsblockLayer:FunctionalTesting",
)

ACCEPTANCE_TESTING = FunctionalTesting(
    bases=(FIXTURE, WSGI_SERVER_FIXTURE),
    name="DericoBliccaActionsblockLayer:AcceptanceTesting",
)


class DericoBliccaActionsblockE2ELayer(PloneSandboxLayer):
    """The Aurora editor's browser site with this add-on installed on top."""

    defaultBases = (PLONE_BLICCA_AURORAEDITOR_BROWSER_FIXTURE,)

    def setUpZope(self, app, configurationContext):
        self.loadZCML(package=derico.blicca.actionsblock)

    def setUpPloneSite(self, portal):
        self.applyProfile(portal, "derico.blicca.actionsblock:default")


E2E_FIXTURE = DericoBliccaActionsblockE2ELayer()

E2E_TESTING = FunctionalTesting(
    bases=(E2E_FIXTURE, WSGI_SERVER_FIXTURE),
    name="DericoBliccaActionsblockLayer:E2ETesting",
)


# Test credentials
TEST_USER_ID = "testuser"
TEST_USER_NAME = "testuser"
SITE_OWNER_NAME = SITE_OWNER_NAME
SITE_OWNER_PASSWORD = SITE_OWNER_PASSWORD
