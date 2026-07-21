"""MongoDB Adapter - Adapter."""


from logging import getLogger

from AccessControl.SecurityInfo import ClassSecurityInfo
from AccessControl.class_init import InitializeClass
from App.special_dtml import DTMLFile

from shared import configuration_permission


# =============================================================================


logger = getLogger('MongoDBA')


# =============================================================================


class Adapter():
    """MongoDB Adapter - Adapter."""

    security = ClassSecurityInfo()

    # ------------------------------------------------------------------------

    manage_options = (
        {'label': 'Adapter', 'action': 'adapter_form'},
    )

    # ------------------------------------------------------------------------

    security.declareProtected(configuration_permission, 'adapter_form')

    adapter_form = DTMLFile('resources/adapter', globals())

    # ------------------------------------------------------------------------

    security.declareProtected(configuration_permission, 'configure')

    def configure(
        self,
        client_host='localhost', client_port=27017,
        database_binding='default', database_name='',
        collection_binding='none', collection_name='',
        REQUEST=None
    ):
        """Configure the MongoDB Adapter."""
        self.configure_client(client_host, client_port)
        self.configure_database(database_binding, database_name)
        self.configure_collection(collection_binding, collection_name)
        logger.info('Configured MongoDBA.')
        if REQUEST is not None:
            return self.adapter_form(
                client=self,
                REQUEST=REQUEST,
                manage_tabs_message='MongoDB Adapter configured.')
        return None


InitializeClass(Adapter)
