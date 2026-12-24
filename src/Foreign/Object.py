# pypurs: raw
def _copyST(m):
    def _st():
        return dict(m)

    return _st


empty: dict = {}


def runST(f):
    return f()


def _fmapObject(m0, f):
    return {k: f(v) for k, v in m0.items()}


def _mapWithKey(m0, f):
    return {k: f(k)(v) for k, v in m0.items()}


def _foldM(bind):
    def _g1(f):
        def _g2(mz):
            def _g3(m):
                acc = mz
                for k, v in m.items():

                    def _step(z, _k=k, _v=v):
                        return f(z)(_k)(_v)

                    acc = bind(acc)(_step)
                return acc

            return _g3

        return _g2

    return _g1


def _foldSCObject(m, z, f, fromMaybe):
    sentinel = object()
    acc = z
    for k, v in m.items():
        r = fromMaybe(sentinel)(f(acc)(k)(v))
        if r is sentinel:
            return acc
        acc = r
    return acc


def all(f):
    def _g(m):
        for k, v in m.items():
            if not f(k)(v):
                return False
        return True

    return _g


def size(m):
    return len(m)


def _lookup(no, yes, k, m):
    return yes(m[k]) if k in m else no


def _lookupST(no, yes, k, m):
    def _st():
        return yes(m[k]) if k in m else no

    return _st


def toArrayWithKey(f):
    def _g(m):
        return [f(k)(v) for k, v in m.items()]

    return _g


def keys(m):
    return list(m.keys())
