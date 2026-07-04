"""MongoDB Adapter - Browser."""


from AccessControl.SecurityInfo import ClassSecurityInfo
from Globals import DTMLFile, InitializeClass

from shared import configuration_permission


# =============================================================================


class Browser(object):
    """MongoDB Adapter - Browser."""

    security = ClassSecurityInfo()

    # ------------------------------------------------------------------------

    manage_options = (
        {'label': 'Browser', 'action': 'browser_form'},
    )

    # ------------------------------------------------------------------------

    security.declareProtected(configuration_permission, 'browser_form')

    browser_form = DTMLFile('browser', globals())


InitializeClass(Browser)
