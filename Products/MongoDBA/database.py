"""MongoDB Adapter - Databases."""


from AccessControl.SecurityInfo import ClassSecurityInfo
from AccessControl.class_init import InitializeClass

from shared import configuration_permission
from shared import connection_permission
from shared import connection_permission


# =============================================================================


class Database(object):
    """MongoDB Adapter - Databases."""

    security = ClassSecurityInfo()

    # ------------------------------------------------------------------------

    database_binding = 'default'

    database_bindings = [
        ('none', 'do not bind to a Database'),
        ('default', 'bind to default Database'),
        ('named', 'bind to named Database'),
    ]

    # ------------------------------------------------------------------------

    database_name = ''

    # ------------------------------------------------------------------------

    _v_database = None

    # ------------------------------------------------------------------------

    _properties = (
        {
            'id': 'database_binding',
            'label': 'Database Binding',
            'type': 'selection',
            'mode': 'rw',
            'select_variable': 'database_bindings',
        },
        {
            'id': 'database_name',
            'label': 'Database Name',
            'type': 'string',
            'mode': 'rw',
        },
    )

    # ------------------------------------------------------------------------

    security.declareProtected(configuration_permission, 'configure_database')

    def configure_database(self, database_binding, database_name):
        """Configure Databases."""
        database_name = database_name.strip()
        if database_binding not in list(dict(self.database_bindings).keys()):
            raise ValueError('Invalid Database binding %r' % database_binding)
        if database_binding == 'named' and not database_name:
            raise ValueError('Database name may not be empty string')
        self.database_binding = database_binding
        self.database_name = database_name

    # ------------------------------------------------------------------------

    security.declareProtected(connection_permission, 'connect_database')

    def connect_database(self):
        """Attempt to connect to the configured Database."""
        self.disconnect_database()
        client = self.get_client()
        if client:
            database_name = None
            if self.database_binding == 'default':
                database_name = 'db'
            elif self.database_binding == 'named':
                database_name = self.database_name
            if database_name:
                self._v_database = client[database_name]

    # ------------------------------------------------------------------------

    security.declareProtected(connection_permission, 'disconnect_database')

    def disconnect_database(self):
        """Disconnect from Database and it's Collection."""
        self.disconnect_collection()
        self._v_database = None

    # ------------------------------------------------------------------------

    security.declareProtected(connection_permission, 'is_database_connected')

    def is_database_connected(self):
        """Return True if Database is connected, False otherwise."""
        return self._v_database and True or False

    # ------------------------------------------------------------------------

    security.declareProtected(retrieval_permission, 'get_database')

    def get_database(self):
        """Return the Database or None."""
        return self._v_database


InitializeClass(Database)
