from effect import check
from urllib.error import HTTPError

try:
    check()
except HTTPError as e:
    assert e.code == 404
else:
    raise SystemExit("plugin still present")
