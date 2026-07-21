"""MongoDB Adapter - Authentication."""


from AccessControl.SecurityInfo import ClassSecurityInfo
from AccessControl.class_init import InitializeClass


# =============================================================================


class Authentication(object):
    """MongoDB Adapter - Authentication."""

    security = ClassSecurityInfo()

    # ------------------------------------------------------------------------

    authentication_active = False

    # ------------------------------------------------------------------------

    authentication_mechanism = 'DEFAULT'

    authentication_mechanisms = [
        ('DEFAULT', 'default (SCRAM-SHA-1 or SCRAM-SHA-256)'),
        ('SCRAM-SHA-1', 'SCRAM-SHA-1'),
        ('SCRAM-SHA-256', 'SCRAM-SHA-256'),
        ('MONGODB-CR', 'MONGODB-CR'),
        ('MONGODB-X509', 'MONGODB-X509'),
        ('GSSAPI', 'GSSAPI'),
        ('PLAIN', 'PLAIN'),
        ('MONGODB-AWS', 'MONGODB-AWS'),
    ]

    # ------------------------------------------------------------------------

    authentication_source = 'admin'

    authentication_username = ''

    authentication_password = ''  # noqa: S105

    # ------------------------------------------------------------------------

    kerberos_service_name = 'mongodb'

    kerberos_canonicalize_host_name = True

    kerberos_service_realm = ''

    # ------------------------------------------------------------------------

    aws_environment_variables = False

    aws_access_key_id = ''

    aws_secret_access_key = ''  # noqa: S105

    aws_session_token = ''  # noqa: S105

    # ------------------------------------------------------------------------

    tls_active = False

    tls_cert_file_path = ''

    tls_ca_file_path = ''

    # ------------------------------------------------------------------------

    _properties = (

        {
            'id': 'authentication_active',
            'label': "Activate Authentication",
            'type': 'boolean',
            'mode': 'rw',
        },
        {
            'id': 'authentication_mechanism',
            'label': "Authentication Mechanism",
            'type': 'selection',
            'mode': 'rw',
            'select_variable': 'authentication_mechanisms',
        },
        {
            'id': 'authentication_source',
            'label': "Authentication Source",
            'type': 'string',
            'mode': 'rw',
        },
        {
            'id': 'authentication_username',
            'label': "Authentication Username",
            'type': 'string',
            'mode': 'rw',
        },
        {
            'id': 'authentication_password',
            'label': "Authentication Password",
            'type': 'string',
            'mode': 'rw',
        },

        {
            'id': 'kerberos_service_name',
            'label': "Kerberos Service Name",
            'type': 'string',
            'mode': 'rw',
        },
        {
            'id': 'kerberos_canonicalize_host_name',
            'label': "Kerberos Canonicalize Host Name",
            'type': 'boolean',
            'mode': 'rw',
        },
        {
            'id': 'kerberos_service_realm',
            'label': "Kerberos Service Realm",
            'type': 'string',
            'mode': 'rw',
        },

        {
            'id': 'aws_environment_variables',
            'label': "AWS Environment Variables",
            'type': 'boolean',
            'mode': 'rw',
        },
        {
            'id': 'aws_access_key_id',
            'label': "AWS Access Key ID",
            'type': 'string',
            'mode': 'rw',
        },
        {
            'id': 'aws_secret_access_key',
            'label': "AWS Secret Access Key",
            'type': 'string',
            'mode': 'rw',
        },
        {
            'id': 'aws_session_token',
            'label': "AWS Session Token",
            'type': 'string',
            'mode': 'rw',
        },

        {
            'id': 'tls_active',
            'label': "Activate TLS encryption",
            'type': 'boolean',
            'mode': 'rw',
        },
        {
            'id': 'tls_cert_file_path',
            'label': "Path to certificate file",
            'type': 'string',
            'mode': 'rw',
        },
        {
            'id': 'tls_ca_file_path',
            'label': "Path to C.A. file",
            'type': 'string',
            'mode': 'rw',
        },

    )


InitializeClass(Authentication)
