PyFinTS (OCA fork)
==================

This is a fork of [python-fints](https://github.com/raphaelm/python-fints),
published on PyPI as `fints-oca`. It is imported as `fints` like the
original, so only one of both can be installed. It runs on the Python and lxml
versions of Odoo 18 (Python 3.10, lxml 4.8) and adds fixes for German banks
which are not released upstream yet. Fixes are offered upstream as well.

Its versions are the upstream version it is based on plus a fork number,
which counts the releases of the fork on that upstream version from 1:
5.0.1.1, 5.0.1.2, ... are based on upstream 5.0.1, and 5.0.2.1 is the first
release based on upstream 5.0.2. Fixes and features alike raise the fork
number; it never is 0, which pip would take for the upstream version itself.

This is a pure-python implementation of FinTS (formerly known as HBCI), a
online-banking protocol commonly supported by German banks.

[Read our documentation for more info](https://python-fints.readthedocs.io)

Maintenance Status 
------------------

This project is maintained, but with limited capacity. Working on this is takes a lot of time and testing since all banks do things differently and once you move a part here, you break an unexpected one over there. Therefore: Bugs will only be fixed by me if they occur with a bank where I have an account. New features will only be developed if I need them. PRs will be merged if they either have a very low risk of breaking things elsewhere (e.g. purely adding new commands) or if I can test them. In any case, things might take a little time until I have the bandwidth to focus on them. Sorry about that :(

Limitations
-----------

* Only FinTS 3.0 is supported
* Only PIN/TAN authentication is supported, no signature cards
* Only the following operations are supported:
  * Fetching bank statements
  * Fetching balances
  * Fetching holdings
  * SEPA transfers and debits (only with required TAN and with specific TAN methods)
* Supports Python 3.9+


Security
--------

If you discover a security issue, please contact us at security@pretix.eu and see our [Responsible Disclosure Policy](https://docs.pretix.eu/trust/security/disclosure/) further information.


Credits and License
-------------------

This library is maintained by Raphael Michel <mail@raphaelmichel.de>
and features major contributions by Henryk Plötz.

Further thanks for improving this library go out to:
Daniel Nowak, Patrick Braune, Mathias Dalheimer, Christopher Grebs, Markus Schindler, and many more.

License: LGPL-3.0.-or-later
