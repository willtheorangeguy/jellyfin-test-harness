"""Example hook for a local build exposing the Orbit contract."""
import sys
sys.path.insert(0, "/work")
from effect import check, wait

wait("custom inventory", check, 60)
