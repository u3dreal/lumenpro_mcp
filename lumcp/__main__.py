# SPDX-FileCopyrightText: 2026 Blender Authors
#
# SPDX-License-Identifier: GPL-3.0-or-later

"""
Entry point for ``python -m lumcp``.
"""

__all__ = ()

import sys

from lumcp import main

sys.exit(main())
