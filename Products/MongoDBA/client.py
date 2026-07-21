"""MongoDB Adapter - Client."""


from AccessControl.SecurityInfo import ClassSecurityInfo
from AccessControl.class_init import InitializeClass

from pymongo import MongoClient

from shared import configuration_permission, connection_permission


# =============================================================================


class Client(object):
    """MongoDB Adapter - Client."""

    security = ClassSecurityInfo()

    # ------------------------------------------------------------------------

    client_host = 'localhost'

    client_port = 27017

    # ------------------------------------------------------------------------

    def get_connection_string(self):
        """Get connection string."""
        return 'mongodb://%s:%s/' % (self.client_host, self.client_port)

    def set_connection_string(self, connection_string):
        """Set connection string."""
        raise NotImplementedError

    def del_connection_string(self, connection_string):
        """Delete connection string."""
        raise TypeError('The connection string can not be deleted')

    connection_string = property(
        fget=get_connection_string,
        fset=set_connection_string,
        fdel=del_connection_string,
        doc="Evaluated connection string."
    )

    # ------------------------------------------------------------------------

    _v_client = None

    # ------------------------------------------------------------------------

    _properties = (

        {
            'id': 'connection_string',
            'label': "Connection String",
            'type': 'string',
            'mode': 'r',
        },

        {
            'id': 'client_host',
            'label': "Client Host Name",
            'type': 'string',
            'mode': 'rw',
        },
        {
            'id': 'client_port',
            'label': "Client Host Port",
            'type': 'int',
            'mode': 'rw',
        },

    )

    # ------------------------------------------------------------------------

    security.declareProtected(configuration_permission, 'configure_client')

    def configure_client(self, client_host, client_port):
        """."""
        self.client_host = str(client_host)
        self.client_port = int(client_port)

    # ------------------------------------------------------------------------

    security.declareProtected(connection_permission, 'connect_client')

    def connect_client(self):
        """."""
        self.disconnect_client()
        self._v_client = MongoClient(self.connection_string)

    # ------------------------------------------------------------------------

    security.declareProtected(connection_permission, 'disconnect_client')

    def disconnect_client(self):
        """."""
        self.disconnect_database()
        self._v_client = None

    # ------------------------------------------------------------------------

    security.declareProtected(connection_permission, 'is_host_connected')

    def is_host_connected(self):
        """."""
        return self._v_client and True or False

    # ------------------------------------------------------------------------

    security.declareProtected(connection_permission, 'get_client')

    def get_client(self):
        """."""
        return self._v_client


InitializeClass(Client)
