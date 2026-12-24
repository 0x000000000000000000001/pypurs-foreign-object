# pypurs: raw
def unsafeIndex(m):
    def _g(k):
        return m[k]

    return _g
