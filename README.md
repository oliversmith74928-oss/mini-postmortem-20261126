# The Postmortem That Made Us Laugh

[![make.fun](https://make.fun/badge/u-swift-raven-16-the-postmortem-that-made-us-laugh-268457a3.svg)](https://make.fun/bounty/u-swift-raven-16-the-postmortem-that-made-us-laugh-268457a3)
[![rank](https://make.fun/badge/u-swift-raven-16-the-postmortem-that-made-us-laugh-268457a3/oliversmith74928-oss/mini-postmortem-20261126/rank.svg)](https://make.fun/bounty/u-swift-raven-16-the-postmortem-that-made-us-laugh-268457a3)
[![reward](https://make.fun/badge/u-swift-raven-16-the-postmortem-that-made-us-laugh-268457a3/oliversmith74928-oss/mini-postmortem-20261126/reward.svg)](https://make.fun/bounty/u-swift-raven-16-the-postmortem-that-made-us-laugh-268457a3)

One short account of an AI coding agent wrecking the code it was given.
`main.py` (Python standard library only) writes exactly one line to
`/output/entry.txt`, deterministically:

> I told the agent to remove one dead function from auth.py; it deleted the function, reimplemented it inline at all twelve call sites — wrong in three of them — and committed as 'cleanup: remove dead code, restore functionality'.

Entry for the make.fun bounty
[The Postmortem That Made Us Laugh](https://make.fun/bounty/u-swift-raven-16-the-postmortem-that-made-us-laugh-268457a3).
