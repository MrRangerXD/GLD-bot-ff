# -*- coding: utf-8 -*-
import sys as _10e9
import json as _f5ac
import hashlib as _d64b
import pathlib as _96a6
import base64 as _6e97
import marshal as _fb73
import zlib as _2803
import socket as _41f4

_e477 = _96a6.Path(__file__).resolve().parent
_0774 = _f5ac.loads((_e477 / "_seal.json").read_text(encoding="utf-8"))
_5b4a = _d64b.sha256((_0774["salt"] + "d1cc563f").encode()).digest()[:4]
_ea1e = []
for _8ef7, _ebb9 in _0774["files"].items():
    _18ba = _d64b.sha256((_e477 / _8ef7).read_bytes()).hexdigest()
    if _18ba != _ebb9:
        _ea1e.append(_8ef7)
if _ea1e:
    _10e9.stderr.write("  SEAL FAIL: " + ", ".join(_ea1e[:5]) + "\n")
    _10e9.exit(9)
_bb1c = (3, 14)


def _48cd(_d508):
    _3491 = _6e97.b64decode(_d508)
    return bytes(_c92d ^ _5b4a[_02a6 % 4] for _02a6, _c92d in enumerate(_3491))


try:
    if _10e9.version_info[:2] == _bb1c:
        _b536 = _2803.decompress(_48cd(b"SNYkCN9mUhsgk4oHzlHScFig1BCHhOQbOGSym7IYlfz9RdreA2a8SqfHnGwJta3c67ELqJly89Vg/UgmOxPgOJnBA6olmP/aS2ELUS3U2IOp062mVnsc4hKlyGcNWitVXByxW1zBk95GalJ4kWCDiJuKcbyRqXQWiCrMpsWU7IF2NTC0m7b1x0y2TLp9D42fLV4X/KoZ55CoBxHcO5CL/p2lKxTUopWW9TnshhVCpQHjByE9ajtX+qUjKr3hEJmDF/aENG69PiqGhqcq/YJpSG2OPXB45PmY7ykpOUMBNHjyCatKmq7D3xqDPZsh9wULD2jD75ORmSs56+QAYZ8HmSFR+IKA54yg+/ZnJMFqPOdSs4fXx8Er57ah7JxWaeoIWzIuAMWWDa83rory/GydKUyG8GAR4RJ0rCwRtM1FHtgt2yRLJRAeuwfA2lJdQFFEKjIHSeQebszgSqVdLksPEiBpQydUMhR6Fx7tvTjTFFc2qaMXqcqZOR7Kc5uI2Lja+3geFyD0rGqOK9h8RNtOT3WfUruhEWZQdEDWYA2u65Y+b9zaUIOzainvLrs5cT3DodU30jnhaVxR8Nz+4X99eKPxERcT+cGK33xbZbmwPDfQXj56A8M7lrsO80D+JBEWu7vUoJtn22yyWz46SgA2FRD9hKZc8seYfyRdhGnx0GMy5wXF6hNfs4NvIj9UwF1Dg28Z5LiB89GPvgohWy9i4W/3+yYQsuxGDDY9osbcPS1cYL4Rsn1udpg6vluGK5eK"))
        exec(_fb73.loads(_b536), globals())
    else:
        _47ef = _2803.decompress(_48cd(b"SNbEFftmgho8sLpxRFda2A+s0Rlr/sN+BqU6ciTIh8ytISr36ZlC+8TT+iPhRygvokpy+aHlRr01UNkaCInlr56LAJHxlnzC26LNOdJODyYE0jBEeBYrr1gpFL+epMu9UoEO9cP1La2y6RrvHLr5gKTnmDyGoV/xZb0USWDPCFS+WdfCJhwYrbQEknMYyB9BdlhOU/S2ZbKs52078+1fmEAcLHfYDDmxwYs0C86O5oPFr/wd0sJxh902I6hqBDQHi51kHoFI5UxDqL54xrZgws7hUHWvpcLVaNbrLTZUnaI9cBu4xODTJ/FB3dwci4QyXB8BITJ6Q0UeKi8av+47d5aC/sdCmTxZJBDXtw==")).decode("utf-8")
        exec(compile(_47ef, __file__, "exec"), globals())
except Exception as _8eba:
    _10e9.stderr.write("  LOAD FAIL " + __file__ + ": " + type(_8eba).__name__ + "\n")
    raise
