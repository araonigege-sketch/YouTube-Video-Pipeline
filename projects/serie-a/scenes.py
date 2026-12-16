"""Serie A full episode: scenes live in one module per part (sc1 … sc9); this file gathers them for the composer."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sc1 import *  # noqa: E402,F401,F403
from sc2 import *  # noqa: E402,F401,F403
from sc3 import *  # noqa: E402,F401,F403
from sc4 import *  # noqa: E402,F401,F403
from sc5 import *  # noqa: E402,F401,F403
from sc6 import *  # noqa: E402,F401,F403
from sc7 import *  # noqa: E402,F401,F403
from sc8 import *  # noqa: E402,F401,F403
from sc9 import *  # noqa: E402,F401,F403
