"""The MSFP version 0 conformance suite: plays a peer against a server
under test and checks it against spec/v0/ (core 0 and the parts) and
OMLP version 0, which the parts carry.

OMLP's checks are omlp's (its conformance/omlp
package); this suite runs them through its MSFP carrier
(msfpconf/carrier.py). It finds the package in a checkout of omlp
beside this repository (../omlp), or in the one OMLP names
(run.py and selftest.py set it from --media)."""

import os
import sys

__version__ = "1.0.0"

HERE = os.path.dirname(os.path.abspath(__file__))
MEDIA = os.path.abspath(os.environ.get("OMLP") or os.path.join(HERE, "..", "..", "..", "omlp"))


def _media_package():
    conf = os.path.join(MEDIA, "conformance")
    if not os.path.isfile(os.path.join(conf, "omlp", "__init__.py")):
        raise SystemExit("OMLP's checks aren't in %s: check out omlp beside msfp-spec (../omlp), "
                         "or name its checkout with --media (or OMLP)" % os.path.join(conf, "omlp"))
    if conf not in sys.path:
        sys.path.insert(0, conf)


_media_package()
