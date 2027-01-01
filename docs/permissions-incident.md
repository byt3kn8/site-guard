# Website check stopped running

*1 January 2027 | Ubuntu, systemd, Linux permissions*

I broke my own monitoring service on purpose, to practise finding the cause from evidence.

| | |
|---|---|
| **Symptom** | The website check failed to start |
| **Evidence** | `ls -la` showed `check.py` in the group `root`, while `config.env` was in `siteguard` |
| **Cause** | The service runs as `siteguard`. That user was no longer in the file's group, so it had no permission to read the code |
| **Fix** | `sudo chgrp siteguard /opt/siteguard/check.py` |
| **Proof** | The next check logged `UP` |

## What I learned
- I first thought the file needed execute permission. It didn't, because Python is the program that runs and it only needs to read the file.
- Two files can have the same permissions and still behave differently, so I check the owner and group too.
- When the check itself is broken, no `DOWN` message appears. No alerts doesn't always mean no problems.