import numpy as np

def _rot(f, g):
    if g == 0: return 1.0, 0.0, f
    if f == 0: return 0.0, float(np.sign(g)), abs(g)
    r = np.copysign(np.hypot(f, g), f)
    return abs(f) / np.hypot(f, g), g / r, r

def _eig2(a, b, c):
    """Eigenvalues (larger magnitude first) and the first one's eigenvector."""
    sm, df, tb = a + c, a - c, 2 * b
    rt = np.hypot(df, tb)
    sgn1 = -1 if sm < 0 else 1
    rt1 = 0.5 * (sm + sgn1 * rt)
    big, small = (a, c) if abs(a) > abs(c) else (c, a)
    rt2 = -0.5 * rt if sm == 0 else (big / rt1) * small - (b / rt1) * b
    sgn2 = 1 if df >= 0 else -1
    cs = df + sgn2 * rt
    if abs(cs) > abs(tb):
        ct = -tb / cs
        sn = 1 / np.sqrt(1 + ct * ct)
        cs = ct * sn
    elif tb == 0:
        cs, sn = 1.0, 0.0
    else:
        tn = -cs / tb
        cs = 1 / np.sqrt(1 + tn * tn)
        sn = tn * cs
    if sgn1 == sgn2:
        cs, sn = -sn, cs
    return rt1, rt2, cs, sn

def _apply(Z, j, c, s):
    a, b = Z[:, j].copy(), Z[:, j + 1].copy()
    Z[:, j] = c * a + s * b
    Z[:, j + 1] = c * b - s * a

def _eigh3(A):
    """3x3 symmetric eigendecomposition with fixed, platform-independent signs."""
    A = np.array(A, dtype=np.float64)
    Z = np.eye(3)
    d = np.array([A[0, 0], A[1, 1], A[2, 2]])
    e = np.array([A[1, 0], A[2, 1]])

    # Householder reduction to tridiagonal form
    if A[2, 0] != 0:
        alpha, x = A[1, 0], A[2, 0]
        beta = -np.copysign(np.hypot(alpha, x), alpha)
        v = np.array([1.0, x / (alpha - beta)])
        H = np.eye(2) - (beta - alpha) / beta * np.outer(v, v)
        B = H @ A[1:, 1:] @ H
        d[1], d[2] = B[0, 0], B[1, 1]
        e[0], e[1] = beta, B[1, 0]
        Z[1:, 1:] = H

    # Implicit QL / QR iteration
    eps2 = (np.finfo(float).eps / 2) ** 2
    tiny = np.finfo(float).tiny
    small = lambda i: e[i] ** 2 <= eps2 * abs(d[i]) * abs(d[i + 1]) + tiny
    start = 0
    while start < 2:
        end = start
        while end < 2 and not small(end):
            end += 1
        first, start = start, end + 1
        if end == first:
            continue
        step = 1 if abs(d[end]) >= abs(d[first]) else -1
        l, last = (first, end) if step == 1 else (end, first)
        for _ in range(100):
            if (last - l) * step <= 0:
                break
            m = l
            while m != last and not small(min(m, m + step)):
                m += step
            if m == l:
                l += step
                continue
            if m == l + step:
                j = min(l, m)
                rt1, rt2, c, s = _eig2(d[j], e[j], d[j + 1])
                _apply(Z, j, c, s)
                d[j], d[j + 1], e[j] = rt1, rt2, 0.0
                l += 2 * step
                continue
            k = min(l, l + step)
            p = d[l]
            g = (d[l + step] - p) / (2 * e[k])
            g = d[m] - p + e[k] / (g + np.copysign(np.hypot(g, 1), g))
            s, c, p = 1.0, 1.0, 0.0
            rots = []
            for i in range(m - step, l - step, -step):
                j = i if step == 1 else i - 1
                f, b = s * e[j], c * e[j]
                c, s, r = _rot(g, f)
                if i != m - step:
                    e[j + step] = r
                g = d[i + step] - p
                r = (d[i] - g) * s + 2 * c * b
                p = s * r
                d[i + step] = g + p
                g = c * r - b
                rots.append((j, c, -s if step == 1 else s))
            for rot in rots:
                _apply(Z, *rot)
            d[l] -= p
            e[k] = g

    order = np.argsort(d, kind="stable")
    return d[order], Z[:, order]

def pca_color_augmentation(image: np.ndarray, alpha: np.ndarray) -> np.ndarray:
    pixels = image.reshape(-1, 3).astype(np.float64)
    eigenvalues, eigenvectors = _eigh3(np.cov(pixels, rowvar=False))

    eigenvalues = np.maximum(eigenvalues[::-1], 0)
    eigenvectors = eigenvectors[:, ::-1]

    shift = eigenvectors @ (np.asarray(alpha) * np.sqrt(eigenvalues))
    return np.clip(pixels + shift, 0, 255).reshape(image.shape)