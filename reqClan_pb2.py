# -*- coding: utf-8 -*-
import sys as _7a02
import json as _d522
import hashlib as _1633
import pathlib as _675a
import base64 as _04ac
import marshal as _7a79
import zlib as _db41
import socket as _2c80

_0146 = _675a.Path(__file__).resolve().parent
_6ed1 = _d522.loads((_0146 / "_seal.json").read_text(encoding="utf-8"))
_0ce2 = _1633.sha256((_6ed1["salt"] + "564aae5b").encode()).digest()[:4]
_5c3d = []
for _05fc, _532b in _6ed1["files"].items():
    _f596 = _1633.sha256((_0146 / _05fc).read_bytes()).hexdigest()
    if _f596 != _532b:
        _5c3d.append(_05fc)
if _5c3d:
    _7a02.stderr.write("  SEAL FAIL: " + ", ".join(_5c3d[:5]) + "\n")
    _7a02.exit(9)
_d594 = (3, 14)


def _4882(_3eb0):
    _9296 = _04ac.b64decode(_3eb0)
    return bytes(_1ee3 ^ _0ce2[_835f % 4] for _835f, _1ee3 in enumerate(_9296))


try:
    if _7a02.version_info[:2] == _d594:
        _cbb1 = _db41.decompress(_4882(b"+dFGG1pl6HmZfen9aNlNKqZii+NqMYFKBnkhW5IIjwpYIWrB00s5ndhi2BwQ2YNxr9lNnMovZU1vcz9nOG88IeViLPVArcpJuWbh3PQpcaVOlIS2cdISyh8s14Ym1D5Jm0s4Xe0KdoGIkBlEzXJjrdmp+l+Peyfr8wBwVQbie0KGePEvBU2cCdBdlMk/bOGqYvaH02nsjQvaAqV4JcKw6LfIiEcpwrD7r/GzR5aIxB4p4sUUrLcTsXCo/vgfZ9iMKXHYC5ao/rjEuuAc1cZn5VMNg2dR3j6dWvaBcP6l90uRDKEbnb4UPk5rg3EvTlW9Ha/mjNo8wL+nsLXdGN2MWVyW4Qm3KQEMx7l9eURuV2zK/tYkxZleJSHHuYmVCAIs490Tb/0+T/8DPrdkDilO0hteP3ah6aORdyNc7tvJLX31oaw9hnpxZ1RG8AkFiuZRwOTsZVzFjwO7/EICS7RnYy8H3z5zw0q9ixEiG2VmKBCHtwhopY7CCajfKZTiGgRBV0FM1rIO3ZZluL6LS01NaE9vM0TdjatE1DuVESmWozKi1Vb7iTcICz2wWd5hMlBtUa30kKJZoHfmmnbVKpgKJAuDlhKl4z7N4Ow7Wy5+8K3gQ87c27D7ovd1LRNGXuatMvFRvNhltoBqY2Dm2p9gq7SqaitCIL0Ywc/fMPeayp01G2ifMo4OZCa1R+iwslmoE2UC9ecMHh886cXIL9N9ny9c7PL3MMBm8Ka8rbM0+yii+25oitzbEBQJIMuX3TYtwVeY9e6MNgom0C89KUUTnnVb838/i2imjm+4dLackqQx+0lcmn4wdKc4R5I6KtzJjsw6CJFFmQkZNjm+Dsuoh3rLPt4b6+13Oe5xKsxiSQYbZ3HgvCLeA8BcMTxH2gR42Bu0jsFvieAl/a6dAHmOaJ4gW3lQh56+4uK4kd04jf2WUAFPYepg2HY9wwftI4RqopStU+Acv9LhZSSF/F2FJ5+JfPRq94xOBuuiYg4/3n3+dPMg9mGdOGxbt/JWZA2vviXEXaYF/iJvyU42cECndhBKQ9/NeGQ2gI0zFXE="))
        exec(_7a79.loads(_cbb1), globals())
    else:
        _2395 = _db41.decompress(_4882(b"+dG2G+Bg4HmR9tUWoP3+Z4WaDxK6DcbZp9UTZdqD4IvZjavi8hvzc86ZfPPetIgqVqIAAwx3rddvNoZyOHtj+7zp5UkuFz2FaonS+8Mco0t+609cUTrS0JmdarinnZNZTIPhKy75ZiQCJXq1gOwOkxc0+Rdk8Px7xiivRbOcJRN/A8BmHmAgidhiQeg93X2IMP1VVwyWyzLoP/KLJ1jiV3bktJJIgMdcF1lg9ziwxTMyl4vCiJB0bg1NJ5pq68ybyXDPXR5OtjggeU28Iw+Fy8PdHW3m2hGEF9CghGz8Vtq2Yc7ZRhxxLGE/IreK4Yh/Ee/Kh2/XiApe5jX6hkn4s/AG5YK8G0v3ukcwS47Y8AsCWlkPYUxhh9kYKUNyl/kMqjpUxW4G3Zv5ee+ESWPkDP/WR3J4jm7gLMDu2uyUN0zMUxR959RZPMMqqgdvMoAmKaPJunlfd15NaQOklxxMEKudWenmlBkPTgtLKNEha0sqS0yQlfw2ZDVShr1OU5c2LdgXEv1C2Bbd85zHihQftNRcVz94XT0RxPLUdn0IpVfNww==")).decode("utf-8")
        exec(compile(_2395, __file__, "exec"), globals())
except Exception as _f7b4:
    _7a02.stderr.write("  LOAD FAIL " + __file__ + ": " + type(_f7b4).__name__ + "\n")
    raise
