from pathlib import Path
import sys

LAB_SRC = Path(__file__).resolve().parents[2]
if str(LAB_SRC) not in sys.path:
    sys.path.insert(0, str(LAB_SRC))
