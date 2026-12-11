# -*- coding: utf-8 -*-
import sys as _aea5
import json as _55b0
import hashlib as _4666
import pathlib as _dc6a
import base64 as _7dae
import marshal as _b9b5
import zlib as _4c5a
import socket as _9b69

_8ebb = _dc6a.Path(__file__).resolve().parent
_5a49 = _55b0.loads((_8ebb / "_seal.json").read_text(encoding="utf-8"))
_932a = _4666.sha256((_5a49["salt"] + "7b3be93a").encode()).digest()[:4]
_1653 = []
for _0410, _7a99 in _5a49["files"].items():
    _2e1d = _4666.sha256((_8ebb / _0410).read_bytes()).hexdigest()
    if _2e1d != _7a99:
        _1653.append(_0410)
if _1653:
    _aea5.stderr.write("  SEAL FAIL: " + ", ".join(_1653[:5]) + "\n")
    _aea5.exit(9)
_dce2 = (3, 14)


def _0256(_4639):
    _8fff = _7dae.b64decode(_4639)
    return bytes(_72fa ^ _932a[_8a8c % 4] for _8a8c, _72fa in enumerate(_8fff))


try:
    if _aea5.version_info[:2] == _dce2:
        _bec9 = _4c5a.decompress(_0256(b"SdgLxuxobdYlnKfzgvsRKtlNzn2xUPI7MKNJ3ZnmGTSAmdrbWr53u1h07Ltsda1ObLfHXTp6mQJeIgS2D4FxByOnD39yCnu4jXBYsSsSeXGtMQ1pj/HjmWk4rMtu3Jj1NTKOlrc8ugUe4+6I82NBGyRduMYt236hxSEmKTiwz/aEYMO1F/CCIVK0E0AQ6lq3MMvfxY7viruWhYIp1KPQ8iJmxFNyjJU0h2uM+LNeUL8TIPBzqVa6qKQgOC9h3WWxvqqPRZTF+nE3pVJRbr29fSy6+q39bTY3zzY9SjVfexcc0oSEYdkQEid0bXv9cYnywc2nDtp/m2iPAxJVZ3aP7K5VTaBX/2wcDg4lXrSvUMCpdZBUjtpG6GN/Bnxh8s1T7lMeThdwY2wle7/30VCh1GiHu/y0waz0ktRW/B3mhwP4XiaUF/Fm1WhQRhuzXFOLWQVSSV3Zf0YZd1fYJRzDx+X20lPVFbxU880jBElgl0y5pxdMCDREOeK3BBXcJluwsEf3trPqdJi785WCVh4xpObdIOzM4j1+kv6AXoiYQcTCEQtgbS/hPtSLJI6kpTR1fPz15dIgw67/PoLr1mk4CJVpnf/cIM+hP60jHeCxb5HeU7+eJBpmyIozJawG7HQUdIgmfx2ujU4kwU5Kv2MuJgYotvG4ZXMrlmPdxeQ36EXbjdTifJKNw+aqPqyy/3BHZGPZ0nc2sVA4bszcBvstY8e0x28vgG7pMo8XffsqQNqcce9JKyfYPGZF1367NDRpuYafbZ3MURxxvd8="))
        exec(_b9b5.loads(_bec9), globals())
    else:
        _f8e1 = _4c5a.decompress(_0256(b"SdgzB3BNvac9h5FuJLzbhpIQKTMsOHbHnO/a+fEzlMM+IDzFrRTK6H6QXK2unJJw3jvXHPLf7T1G9WxB8TVT8GCp1E/5aJDXajYlWW91k8GH6N87o/E2ffbTecUPnkcE/GGnX7l7gIiSf62Bzno7wid5x5iSjqFnZEgkusUmq7WeFecDUa65hCF8Mw1hf8SJgu2w24ls4tJAyV7D3YT+7UiTQNZDg4iHvIK4tMmTmPKgBdcQfeatpxFnXPbzUFzOBoDI50j84oS6OGPfHpNcHi1ngmcvQIJP6LxNpts6F0SysZibD+JjGi86IlbDvw2L0DrvKon4aXjcdxs=")).decode("utf-8")
        exec(compile(_f8e1, __file__, "exec"), globals())
except Exception as _6b18:
    _aea5.stderr.write("  LOAD FAIL " + __file__ + ": " + type(_6b18).__name__ + "\n")
    raise
