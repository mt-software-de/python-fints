fints-oca: a fork of python-fints
=================================

This is a fork of [python-fints](https://github.com/raphaelm/python-fints)
by Raphael Michel, published on PyPI as `fints-oca` for the FinTS addons of
the [Odoo Community Association](https://github.com/OCA). It is imported as
`fints` like the original, so only one of both can be installed. It also runs
on Python 3.10 and with lxml from 4.8 on, where upstream requires Python 3.11
and lxml 6, and adds fixes for German banks which are not released upstream
yet. Each change is offered upstream as well; once upstream releases it, the
fork drops it.

Please report problems with the changes below or with the packaging in the
[issues of this fork](https://github.com/mt-software-de/python-fints/issues),
everything else upstream.

Its versions are the upstream version it is based on plus a fork number,
which counts the releases of the fork on that upstream version from 1:
5.0.1.1, 5.0.1.2, ... are based on upstream 5.0.1, and 5.0.2.1 is the first
release based on upstream 5.0.2. Fixes and features alike raise the fork
number; it never is 0, which pip would take for the upstream version itself.

Changes compared to upstream
----------------------------

Each change is a branch of its own, offered upstream. Which upstream pull
request belongs to which change, and how the fork is built from them, is in
[issue #1](https://github.com/mt-software-de/python-fints/issues/1).

* End the bootstrap mode once the standing dialog is initialized
* Detect a TAN required for the dialog initialization in the response to HKIDN
* Use security profile PIN:2 in the signature of two step methods
* Allow to limit the version of a command with `max_command_versions`
* Send a command again with a TAN segment if the bank requires one despite
  its parameters
* Accept the answer to a decoupled status poll without HITAN
* Mask the PIN only in the thread which logs the message
* Time out a request the bank does not answer
* Verification of Payee: take the result of a batch from its payment status
  report, poll a pending result and execute a full match right away, ask for
  the confirmation of every other result, raise the bank's texts when it
  rejects a transfer
* Verification of Payee at Consorsbank: confirm it with the TAN segment first,
  and send an order for the execution which the bank only checked
* Raise the error of the bank if it aborts the dialog in its answer to a TAN,
  do not end a dialog which the bank aborted (9800)
* Raise the bank's text for a 9010 or a 9340 rejecting an order in an
  initialized dialog, instead of taking it for a wrong PIN
* Continue a fetch which was paused for a TAN with a client restored from
  its data, e.g. when the TAN arrives in another request of a web app
* Raise the bank's error for a fetch it rejects, e.g. after a wrong TAN,
  instead of returning no transactions
* Keep the text of MT940 transactions, e.g. a reference like RE-0000123,
  which was read as RE+0000123
* Say that the selected TAN method is not allowed by the bank any more,
  instead of "Authentication data wrong?"
* Raise the bank's texts when it rejects the TAN segment of a command,
  e.g. for an unknown TAN medium, instead of a bare exception
* Raise the bank's texts when it rejects the TAN of the login or of the
  list of accounts without aborting the dialog, instead of taking the
  login as confirmed

About python-fints
------------------

This is a pure-python implementation of FinTS (formerly known as HBCI), a
online-banking protocol commonly supported by German banks.

[Read our documentation for more info](https://python-fints.readthedocs.io)

Maintenance Status 
------------------

The fork is maintained by [mt-software-de](https://github.com/mt-software-de) for the
Odoo addons which use it. The status of upstream python-fints, in the words of its maintainer:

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
* Supports Python 3.10+


Security
--------

If you discover a security issue in the changes of this fork, please report it
privately on [GitHub](https://github.com/mt-software-de/python-fints/security/advisories/new).
For a security issue of python-fints itself, please contact security@pretix.eu and see their [Responsible Disclosure Policy](https://docs.pretix.eu/trust/security/disclosure/) for further information.


Credits and License
-------------------

python-fints is maintained by Raphael Michel <mail@raphaelmichel.de>
and features major contributions by Henryk Plötz. This fork is maintained by
[mt-software-de](https://github.com/mt-software-de).

Further thanks for improving this library go out to:
Daniel Nowak, Patrick Braune, Mathias Dalheimer, Christopher Grebs, Markus Schindler, and many more.

License: LGPL-3.0.-or-later
