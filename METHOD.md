# Original analysis routines

Selected functions from the first implementation, shoes_gls.py. These excerpts show the method and depend on the original analysis environment. Use [the standalone program](reproduce.py) for the limited offline replay.

~~~python
def gls():
    y, L, C, _ = load_all()
    cf = np.linalg.cholesky(C)
    Lw = np.linalg.solve(cf, L)
    yw = np.linalg.solve(cf, y)
    A = Lw.T @ Lw
    cq = np.linalg.inv(A)
    q = cq @ (Lw.T @ yw)
    r = yw - Lw @ q
    return y, L, q, cq, float(r @ r)
~~~
