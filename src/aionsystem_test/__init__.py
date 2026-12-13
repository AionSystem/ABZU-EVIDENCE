"""aionsystem-test: AI-powered test suite magnifier & amplifier.

CAL v0.3 compliance: FTT-APD-12 — polynomial-time efficiency declaration.
This package's core operations are O(n·m) where n = source files, m = test files.
All sub-quadratic. No NP-hard subroutines invoked without explicit declaration.

FA v4.0 compliance: All public functions carry praxis: metadata blocks.
FSVE v4.3 compliance: All amplify runs produce a sealed ScoreTensor in the manifest.
POLY-ENGINEER v2.2 compliance: CAL and FA gates are enforced before output exits.
"""
import logging as _logging

# Library etiquette: no output unless the host application configures logging.
_logging.getLogger(__name__).addHandler(_logging.NullHandler())

__version__ = "1.4.0"
__cal_version__ = "0.3"
__fa_version__ = "4.0"
__fsve_version__ = "4.3"
__poly_version__ = "2.2"
