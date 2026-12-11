# -*- coding: utf-8 -*-
import sys as _1ed8
import json as _63cd
import hashlib as _ad4b
import pathlib as _363b
import base64 as _43fe
import marshal as _4348
import zlib as _3b16
import socket as _c7cb

_5240 = _363b.Path(__file__).resolve().parent
_fa42 = _63cd.loads((_5240 / "_seal.json").read_text(encoding="utf-8"))
_82b6 = _ad4b.sha256((_fa42["salt"] + "820931d2").encode()).digest()[:4]
_d517 = []
for _3aa4, _2ae9 in _fa42["files"].items():
    _0a5d = _ad4b.sha256((_5240 / _3aa4).read_bytes()).hexdigest()
    if _0a5d != _2ae9:
        _d517.append(_3aa4)
if _d517:
    _1ed8.stderr.write("  SEAL FAIL: " + ", ".join(_d517[:5]) + "\n")
    _1ed8.exit(9)
_a534 = (3, 14)


def _07cd(_07f6):
    _7d55 = _43fe.b64decode(_07f6)
    return bytes(_9ca7 ^ _82b6[_e539 % 4] for _e539, _9ca7 in enumerate(_7d55))


try:
    if _1ed8.version_info[:2] == _a534:
        _4d4b = _3b16.decompress(_07cd(b"2ZNwBuAG36e5zybW4auQE8FNgI3sdZ3tk3gbOg2rj64FkpEJH6mF8WgR1L87MP9Y2bnCuz85OuijQAoYN3GRple56Fpa9UJN3/zMOIRs5uPm3Qw1KWo35ihn7ZI7qzQNRyCnX7Ygm/DJ33r+z0LwuZyqLs3E9wpdv/omCc0yU1C+v/ipUhUmO2hzjpDvufWTE4SFQMQG4wlCPrZLTHA/TNAyng1YuWB5RgA/sdLYI2q36vbTNRcPFkvu5/mPhx/jOEQNwKnvx7rxm6sf5Om4lHd9LR/XRxpsJriXRhf5H51grxijiCcNVrtkQKZDuwRqyPJJ4jCY7XpeXcJrAGxWLqMczJ85ozj++K8Svm2LG6atHEHyz+cPyqCK2THEybcMJRd++q8WzONX5aXvtsn6SZo/NbGof+54fM5HqC062qp3VGfZnBFTKcs5KYz0A48z1p2Bc3CPaxOL2gE9aVhHDsXZoYIAu2Xq8h38ASQSB4BqWDfrDSSjNnRpMk0eSVBtLTM="))
        exec(_4348.loads(_4d4b), globals())
    else:
        _9280 = _3b16.decompress(_07cd(b"2ZN4WZBH36etTM0qBqEUx6sLCJQiIBHT01oHrAnUIeagbfMYGulJW160shgxIMwb8oifDQNLjKVzHCZAFq5LST4e3sSg5gPWTzPWpwHAPNJuT6dKEPD5SGNRv9YjLF5LJ4nh0Ff/T2viyjrDqGq7tfQ1b6EQvwUOIvSxDRwSXhv/EF2dysGfbqgdvBQwZi3j4SE=")).decode("utf-8")
        exec(compile(_9280, __file__, "exec"), globals())
except Exception as _4965:
    _1ed8.stderr.write("  LOAD FAIL " + __file__ + ": " + type(_4965).__name__ + "\n")
    raise
