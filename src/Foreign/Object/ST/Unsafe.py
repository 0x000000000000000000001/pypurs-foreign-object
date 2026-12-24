# pypurs: raw
def unsafeFreeze(m):
    def _st():
        return m

    return _st
