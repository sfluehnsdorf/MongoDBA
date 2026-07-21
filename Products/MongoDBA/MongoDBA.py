"""MongoDB Adapter."""


from logging import getLogger
from urllib import quote

from AccessControl.SecurityInfo import ClassSecurityInfo
from AccessControl.class_init import InitializeClass
from App.special_dtml import DTMLFile
from OFS.PropertyManager import PropertyManager
from OFS.role import RoleManager
from OFS.SimpleItem import SimpleItem

from adapter import Adapter
from authentication import Authentication
from automation import Automation
from browser import Browser
from client import Client
from collection import Collection
from connection import Connection
from database import Database
from reference import Reference


# =============================================================================


logger = getLogger('MongoDBA')


# =============================================================================


class MongoDBA(
    Adapter, Browser, Reference, Automation, Connection, Collection, Database,
    Authentication, Client, SimpleItem, PropertyManager, RoleManager
):
    """MongoDB Adapter."""

    security = ClassSecurityInfo()

    meta_type = 'MongoDBA'

    _properties = (
        Automation._properties +
        PropertyManager._properties +
        Client._properties +
        Authentication._properties +
        Database._properties +
        Collection._properties
    )

    manage_options = (
        Adapter.manage_options +
        Browser.manage_options +
        Reference.manage_options +
        PropertyManager.manage_options +
        RoleManager.manage_options +
        SimpleItem.manage_options
    )


InitializeClass(MongoDBA)


# =============================================================================


add_MongoDBA_form = DTMLFile('resources/add', globals())


def add_MongoDBA(self, id, title='', REQUEST=None):
    """Add a new MongoDBA instance."""
    instance = MongoDBA(id)
    instance.id = id
    instance.title = title
    id = self._setObject(id, instance)
    if REQUEST is not None:
        try:
            url = self.DestinationURL()
        except Exception:
            url = REQUEST['URL1']
        REQUEST.RESPONSE.redirect(
            '%s/%s/manage_main?update_menu=1' % (url, quote(id)))
