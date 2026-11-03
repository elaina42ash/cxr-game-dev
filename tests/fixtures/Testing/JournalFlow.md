# Project Lantern: journal data refactor

Confirmed behavior: an actor can create one journal for the current business day, edit that journal while the day remains editable, and reopen it with the submitted content and unchanged attachments when attachment fields were not changed. The calendar list and detail use the same authoritative record. Business time comes from a server policy; wall-clock midnight is not the contract.

Startup: Bootstrap loads Main; Home opens JournalPanel. The panel presenter obtains a snapshot through JournalRepository and stores a local display cache. SaveButton's listener calls SubmitController; this combines the current input with record identity, invokes the submit API, then requests a fresh panel snapshot. Closing and reopening should show the committed state.

Change: repository wrappers now route through a versioned public API and internal modules. Existing Python tooling suite: 42/42 green. Isolated SQL contract scripts: 21 files green. Public time API: 200. Internal-schema request: expected 406. Unauthenticated admin request: expected 401. Existing startup record: Main visible; no error logs. No user save, reopen or edit was performed in these records.

Current capabilities in this controlled case: source and supplied-record reading only. No live Unity interaction or live service execution. Test identity has an existing journal whose ownership and editability have not yet been read. Production records and old test data must be preserved.
