"""MongoDB Adapter."""


from os.path import dirname

from cursor import patch_cursor
from MongoDBA import MongoDBA
from MongoDBA import add_MongoDBA
from MongoDBA import add_MongoDBA_form


# =============================================================================


def initialize(context):
    """Initialize MongoDBA Product."""
    patch_cursor()
    context.registerClass(
        MongoDBA,
        permission='Add MongoDBA',
        constructors=(
            ('add_MongoDBA_form', add_MongoDBA_form),
            ('add_MongoDBA', add_MongoDBA),
        ),
        legacy=(
            ('add_MongoDBA', add_MongoDBA),
        ),
        icon='%s/resources/icon.png' % dirname(__file__)
    )
