"""MongoDB Adapter - Collections."""


from AccessControl.SecurityInfo import ClassSecurityInfo
from AccessControl.class_init import InitializeClass

from shared import configuration_permission
from shared import connection_permission
from shared import retrieval_permission


# =============================================================================


class Collection(object):
    """MongoDB Adapter - Collections."""

    security = ClassSecurityInfo()

    # ------------------------------------------------------------------------

    collection_binding = 'none'

    collection_bindings = [
        ('none', 'do not bind to a Collection'),
        ('named', 'bind to named Collection'),
    ]

    # ------------------------------------------------------------------------

    collection_name = ''

    # ------------------------------------------------------------------------

    _properties = (
        {
            'id': 'collection_binding',
            'label': 'Collection Binding',
            'type': 'selection',
            'mode': 'rw',
            'select_variable': 'collection_bindings',
        },
        {
            'id': 'collection_name',
            'label': 'Collection Name',
            'type': 'string',
            'mode': 'rw',
        },
    )

    # ------------------------------------------------------------------------

    _v_collection = None

    # ------------------------------------------------------------------------

    security.declareProtected(configuration_permission, 'configure_collection')

    def configure_collection(self, collection_binding, collection_name):
        """Configure Collections."""
        collection_name = collection_name.strip()
        if (
            collection_binding not in list(dict(
                self.collection_bindings).keys())
        ):
            raise ValueError(
                'Invalid Collection binding %r' % collection_binding)
        if collection_binding == 'named' and not collection_name:
            raise ValueError('Collection name may not be empty string')
        self.collection_binding = collection_binding
        self.collection_name = collection_name

    # ------------------------------------------------------------------------

    security.declareProtected(connection_permission, 'connect_collection')

    def connect_collection(self):
        """."""
        self.disconnect_collection()
        database = self.get_database()
        if database:
            collection_name = None
            if self.collection_binding == 'named':
                collection_name = self.collection_name
            if collection_name:
                self._v_collection = database[collection_name]

    # ------------------------------------------------------------------------

    security.declareProtected(connection_permission, 'disconnect_collection')

    def disconnect_collection(self):
        """."""
        self._v_collection = None

    # ------------------------------------------------------------------------

    security.declareProtected(connection_permission, 'is_collection_connected')

    def is_collection_connected(self):
        """."""
        return self._v_collection and True or False

    # ------------------------------------------------------------------------

    security.declareProtected(retrieval_permission, 'get_collection')

    def get_collection(self):
        """."""
        return self._v_collection


InitializeClass(Collection)
