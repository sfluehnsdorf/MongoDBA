# =============================================================================


from AccessControl import ClassSecurityInfo
from AccessControl.ZopeGuards import guard
from Globals import InitializeClass
from pymongo.cursor import Cursor


# =============================================================================


def next(self):
    """Wrapper function guarding each iterator result.

    This is the same function as AccessControl.ZopeGuards.SafeIter.next but I
    couldn't just assign it, hence the duplication."""
    ob = self._next()
    if self.container:
        guard(self.container, ob)
    return ob


# =============================================================================


def set_container(self, container):
    """Setter for container to guard items against in next() function.

    As the Cursor is created without any knowledge of Zope, we need to specify
    the Zope based container for the cursor at a later time."""
    self.container = container


# =============================================================================


def patch_cursor():
    """Apply patches to pymongo's Cursor to make it accessible from Zope."""

    # -----------------------------------------------

    # Save the Cursor's next() function under a different name.
    Cursor._next = Cursor.next

    # Replace the Cursor's next() function with our wrapper function.
    Cursor.next = next

    # -----------------------------------------------

    # Variable to store the container.
    Cursor.container = None

    # Patch Cursor by adding the set_container function to it.
    Cursor.set_container = set_container

    # -----------------------------------------------

    # Make Cursor fully accessible from Zope.
    Cursor.__allow_access_to_unprotected_subobjects__ = 1

    # Initialize the python Class with Zope's security info.
    Cursor.security = ClassSecurityInfo()
    InitializeClass(Cursor)
