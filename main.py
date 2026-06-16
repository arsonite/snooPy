#!/usr/bin/env python3.11

# Copyright (C) 2024-2026 Burak Günaydin
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in
# all copies or substantial portions of the Software.

# Standard-library imports
import sys

# Third-party imports
from teatype.enum import XTerm
from teatype.logging import *
from teatype.io import clear_shell, file, path, shell

# Local imports
from src.banners import app_banner
from src.workspace import setup_workspace

if __name__ == "__main__":
    try:
        clear_shell()
        
        log(app_banner())
    
        workspace_path, profiles_path = setup_workspace()
    except KeyboardInterrupt:
        print(f'\n\n{XTerm.YELLOW}Interrupted by user{XTerm.RESET}\n')
        sys.exit(0)
