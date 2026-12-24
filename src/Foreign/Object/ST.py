# pypurs: raw
def new():
    return {}


def peekImpl(just):
    def _g1(nothing):
        def _g2(k):
            def _g3(m):
                def _st():
                    return just(m[k]) if k in m else nothing

                return _st

            return _g3

        return _g2

    return _g1


def poke(k):
    def _g1(v):
        def _g2(m):
            def _st():
                m[k] = v
                return m

            return _st

        return _g2

    return _g1


def delete(k):
    def _g(m):
        def _st():
            m.pop(k, None)
            return m

        return _st

    return _g
