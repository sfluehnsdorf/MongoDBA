Products.MongoDBA
=================

This is a Database Adapter Product for the Zope Web Application Server to
connect to the MongoDB database server using the pymongo library. Besides the
connection to the server, a database and a collection can optionally be
specified as well. The database can then be accessed from within Zope, for
example within a Python Script or a Page Template.

Tested to work with Zope releases 6.1, 5.14.2, 4.8.11 (Python 3 and 2), and
2.13.30. Comprehensive tests with versions of pymongo are yet to be completed.

This is an unreleased Product and therefore not yet available on www.pypi.org


Usage
-----

The MongoDBA integrates the pymongo API into Zope by applying Zope's security
to pymongo's Cursor object. Once connected, the MongoDBA provides to three
methods to access the database using python code:

* get_client() which returns the `MongoClient`_
* get_database() which returns the `Database`_
* get_collection() which returns the `Collection`_

With either of these a user can query the MongoDB database.

.. _MongoClient: https://pymongo.readthedocs.io/en/4.17.0/api/pymongo/mongo_client.html#pymongo.mongo_client.MongoClient
.. _Database: https://pymongo.readthedocs.io/en/4.17.0/api/pymongo/database.html
.. _Collection: https://pymongo.readthedocs.io/en/4.17.0/api/pymongo/collection.html


Copyright
---------

Copyright (c) 2017 - 2026, Sebastian Lühnsdorf.

This software is not based on or uses parts of a release by a third party.

MongoDBA requires pymongo to be installed.


License
-------

This product is published under the Zope Public License 2.1 (ZPL). A copy of
the license can be found in the Product's directory.


More Information
----------------

Please visit `www.lue.co`_ (English), `www.lü.com`_ (deutsch) and
`www.github.com`_ for for more and current information.

.. _www.lue.co: https://www.lue.co/MongoDBA
.. _www.lü.com: https://www.lü.com/MongoDBA
.. _www.github.com: https://github.com/sfluehnsdorf/MongoDBA
