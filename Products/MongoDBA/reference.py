"""MongoDB Adapter - Reference."""


from AccessControl.SecurityInfo import ClassSecurityInfo
from AccessControl.class_init import InitializeClass
from App.special_dtml import DTMLFile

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

    reference_form = DTMLFile('resources/reference', globals())


InitializeClass(Reference)
