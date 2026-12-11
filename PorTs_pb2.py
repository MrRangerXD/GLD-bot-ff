# -*- coding: utf-8 -*-
import sys as _7238
import json as _a77b
import hashlib as _d990
import pathlib as _eead
import base64 as _f9e1
import marshal as _bf24
import zlib as _4b0a
import socket as _add2

_c131 = _eead.Path(__file__).resolve().parent
_afe4 = _a77b.loads((_c131 / "_seal.json").read_text(encoding="utf-8"))
_1bae = _d990.sha256((_afe4["salt"] + "ce4f23bf").encode()).digest()[:4]
_9470 = []
for _1de3, _265e in _afe4["files"].items():
    _3c70 = _d990.sha256((_c131 / _1de3).read_bytes()).hexdigest()
    if _3c70 != _265e:
        _9470.append(_1de3)
if _9470:
    _7238.stderr.write("  SEAL FAIL: " + ", ".join(_9470[:5]) + "\n")
    _7238.exit(9)
_cc60 = (3, 14)


def _3407(_7589):
    _fb16 = _f9e1.b64decode(_7589)
    return bytes(_2d2e ^ _1bae[_ec32 % 4] for _ec32, _2d2e in enumerate(_fb16))


try:
    if _7238.version_info[:2] == _cc60:
        _83e2 = _4b0a.decompress(_3407(b"DcR3TKhw6FlhAImuvB7DGeeUjJfFui6EQzuhid8F/3iwXJA/0Jfvj8g9KZxS1pju1e9aNsz8uE0qvR3yKIGqiKBAZK3Bvpvp13GayoMffHMLnCq1EGXE5rtp9PJzhrDd1u33NHyeJM90HR1f4jTYTvUbPSNMPm6G8GIzNxGbo6FZFTPTY2IzS/RZGwmoHj9KLh15yBYRVYCyq/4jA79WuzBaT0h+1BoOJAm+0zZPATz8M91ditHabYZIN0PlWPSWr9Req6BEXsQIroFbGKsahyEL3+16rf4atBVEZzTz4yMaZX4pwh5SGE+yL4P6OTlH3rPgjqi3QyVm5+jQTEVgzWTC/oDo9v/ZVGg6Km0oOXI/BmMPTk3lQyt8kHZlDe1oURBH80O233nxFGf2K11nXRkRqALyRyeTC9zeqv39S/EgtURzEQTGt24wHI8v8VKp/DcNyN6ZkgLmuO+L8EfNcatR5+FQVIkQrqy1VUUkZ5ayPyYpb1puIdqKmU0zZCjYYr+o/NO2KgZh5EgjdD0p0fzPyFasGTWd/rmEckwGXyvRD8CN/iC0G6CMZyc9WlEONc4pkcnZzpM6Qolu6kYossN7aQwM6y6gg3J/2troQYHt9wiqnkGW720kNrdrgRRJO9TPdQR5l7R9h66eZUFgDaeq+68sL3X1CG82nZuZR6KalzVdRv2t3lQiuR1fEeuGQO7uU+ui7y85A8m5VNErk7NVQKBBckGnFHPOy/IXVBGWba9TL5gvUZjiz27Q2t8tyyowKWYzg4O9svn613eUfh+XMsit4ktT/9343ixXpXegTZe0OIXeEq4LM9gn5I+IiVnmpTMNHQKG3uOrv4182IM0Y1D0nDxtBWcWguoDqg3P0XjZ4o5HEyYyg6vsttH6vtaXC/BCbE9TJlkPA9LV3g7xJf4kr/61yqR25P+ZtXJkrWn8mvesLw/le2SXax2LUfdXCz1FZd4iccvshONmH2vry8FYxhHXXmMzala58G2DWMQRkc5KSbPx3mBESwDD2J5CtXqtvS+OGHTNIPEqRznpaaauRuRSGaUVxMqX58B07seKVzRRoyOk+sA94p3iG2YK3QiudxTDYYlgaevKaCbk4V2Qy7kB3RDeZyrTg+TAhBFzGWg18nDIDebSwy0gSuExj58bNACZ8IeLChyVoiZfcpRLCIdidV0Kls4="))
        exec(_bf24.loads(_83e2), globals())
    else:
        _fc84 = _4b0a.decompress(_3407(b"DcSfjKyQ0C9hmOVmf7U9flEKj7q5qthDRZooO3+Wb3E/ezPnUazu5zGvo3fqoIRuLSypTv6se+2IocX90TvsOzbSLpswlwyMFlROQRV3AhgINk9+xTpGDA/j0VWKV08UMceapa2Z8O3dksKei5xYFCFQ1ZcItt2ghhov+rmujnYF5EzzKGMii/RMO0ZuO00+TIJh6LqzbDmUNZndr9zApNnR5UC6sdFwjQZ5OSGm0KK5eekRbGhCIJ8OcRv0I61/k4YDCq5a3b+6pw8Q2LQK1Wbs9rnhLoyLaLtjIMH8w3nJgKepvmvPKi9g791k+RE38FP2EIVxSF1OF/x1CvR0YQLnReRmBeZQJKlovbYzaSpIaaCibwMEdx7Dx31uZ6BnJ0PQ6UcmeQ5NmesFR8UDUIAjb6MiwTuWAkW6A0kmYp82GchNPL+K0SNqb3iTR7J41sq7kBbXHrKG9QQxjOvlMojEPYnRrzxsmPQzoET4j/JUubQ+OpE/gyHbsAmDtRt5Zw0squiTda1Wtf1KjUzXoPbIJpzk/Blquf3BHwDlMMV7t4eFnzMcKGd16PKby8cyM5WuCKmEgItdKr3kUrqx0vGQ48oT7b9amfEQF9xazHJmrjppw0ubFCH+osWPWUq45vN2Jugz6M4DCvYT3KBmXN8TuYCpLeMSil0OlS5X/VSBCWTj2dM=")).decode("utf-8")
        exec(compile(_fc84, __file__, "exec"), globals())
except Exception as _2093:
    _7238.stderr.write("  LOAD FAIL " + __file__ + ": " + type(_2093).__name__ + "\n")
    raise
