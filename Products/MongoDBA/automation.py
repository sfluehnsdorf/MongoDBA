"""MongoDB Adapter - Automation."""


from logging import getLogger

from AccessControl.SecurityInfo import ClassSecurityInfo
from AccessControl.class_init import InitializeClass
from Persistence import Persistent


# =============================================================================


logger = getLogger('MongoDBA')


# =============================================================================


class Automation(object):
    """MongoDB Adapter - Automation."""

    security = ClassSecurityInfo()

    # ------------------------------------------------------------------------

    automatically_connect_on_startup = True

    automatically_connect_on_query = False

    # ------------------------------------------------------------------------

    _properties = (
        {
            'id': 'automatically_connect_on_startup',
            'label': "Automatically Connect On Startup",
            'type': 'boolean',
            'mode': 'rw',
        },
        {
            'id': 'automatically_connect_on_query',
            'label': "Automatically Connect On Query",
            'type': 'boolean',
            'mode': 'rw',
        },
    )

    # ------------------------------------------------------------------------

    def __setstate__(self, state):
        """Auto-Connect MongoDBA."""
        Persistent.__setstate__(self, state)
        if self.automatically_connect_on_startup and self.connection_string:
            path = self.absolute_url()
            try:
                self.connect()
                logger.info('Auto-Connected MongoDBA %r.', path)
            except Exception:
                logger.exception('Error auto-connecting MongoDBA %r.', path)


InitializeClass(Automation)
