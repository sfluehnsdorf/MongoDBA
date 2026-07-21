"""MongoDB Adapter - Connection."""


from logging import getLogger

from AccessControl.SecurityInfo import ClassSecurityInfo
from AccessControl.class_init import InitializeClass

from shared import connection_permission


# =============================================================================


logger = getLogger('MongoDBA')


# =============================================================================


class Connection(object):
    """MongoDB Adapter - Connection."""

    security = ClassSecurityInfo()

    # ------------------------------------------------------------------------

    security.declareProtected(connection_permission, 'connect')

    def connect(self, REQUEST=None):
        """Connect the MongoDB Adapter."""
        self.connect_client()
        self.connect_database()
        self.connect_collection()
        logger.info('Connected MongoDBA.')
        if REQUEST is not None:
            return self.adapter_form(
                client=self,
                REQUEST=REQUEST,
                manage_tabs_message='MongoDB Adapter connected.')
        return None

    # ------------------------------------------------------------------------

    security.declareProtected(connection_permission, 'connect')

    def disconnect(self, REQUEST=None):
        """Disconnect the MongoDB Adapter."""
        self.disconnect_client()
        logger.info('Disconnected MongoDBA.')
        if REQUEST is not None:
            return self.adapter_form(
                client=self,
                REQUEST=REQUEST,
                manage_tabs_message='MongoDB Adapter disconnected.')
        return None

    # ------------------------------------------------------------------------

    security.declareProtected(connection_permission, 'connect')

    def reconnect(self, REQUEST=None):
        """Connect the MongoDB Adapter."""
        self.disconnect()
        self.connect()
        logger.info('Reconnected MongoDBA.')
        if REQUEST is not None:
            return self.adapter_form(
                client=self,
                REQUEST=REQUEST,
                manage_tabs_message='MongoDB Adapter reconnected.')
        return None


InitializeClass(Connection)
