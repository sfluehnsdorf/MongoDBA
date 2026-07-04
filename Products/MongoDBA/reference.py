"""MongoDB Adapter - Reference."""


from AccessControl.SecurityInfo import ClassSecurityInfo
from Globals import DTMLFile, InitializeClass

from shared import configuration_permission


# =============================================================================


class Reference(object):
    """MongoDB Adapter - Reference."""

    security = ClassSecurityInfo()

    # ------------------------------------------------------------------------

    manage_options = (
        {'label': 'Reference', 'action': 'reference_form'},
    )

    # ------------------------------------------------------------------------

    security.declareProtected(configuration_permission, 'reference_form')

    reference_form = DTMLFile('reference', globals())


InitializeClass(Reference)
