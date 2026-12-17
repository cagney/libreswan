# Identify a test's scripts.
#
# Copyright (C) 2026 Andrew Cagney
#
# This program is free software; you can redistribute it and/or modify it
# under the terms of the GNU General Public License as published by the
# Free Software Foundation; either version 2 of the License, or (at your
# option) any later version.  See <https://www.gnu.org/licenses/gpl2.txt>.
#
# This program is distributed in the hope that it will be useful, but
# WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY
# or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU General Public License
# for more details.

from pathlib import Path

from fab.datautil import *
from fab import scripts

class Test:
    def __init__(self, directory, guests, commands):
        self.name = directory.name
        self.directory = directory
        self.commands = commands
        self.guests = guests

        self.skip = False
        self.wip = False
        self.good = False
        self.status = "skiptest"

        description = Path(directory, "description.txt")
        if description.is_file():
            with open(description, "r") as f:
                t = f.read()
                if t.startswith("SKIPTEST:"):
                    self.skip = True
                    self.status = "skiptest"
                elif t.startswith("WIP:"):
                    self.wip = True
                    self.status = "wip"
                else:
                    self.good = True
                    self.status = "good"

        platforms = Set()
        for guest in self.guests:
            # ignore NIC needing linux
            if guest.host.name in ("nic"):
                continue;
            platforms.add(guest.platform)
        self.platforms = sorted(platforms)

def load(directory, logger):

    (guest, commands) = scripts.load(directory, logger)
    if guest and commands:
        logger.debug("{directory} {guest} {commands}")
        return Test(directory, guest, commands)

    logger.warning("no commands in {directory}")
    return None
