"""Compare triangle clipping assembly with the edge-support Fourier formulas.

Run with Python 3 and NumPy. All tests are diagnostic, not proof certificates.
"""
from itertools import product
from math import floor, pi

import numpy as np


# Geometric assembly uses only vertices, affine triangle gradients and polygon areas.
TRIANGLES = (((0, 0), (1, 0), (1, 1)), ((0, 0), (1, 1), (0, 1)))


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def clip(poly, start, end):
    result = []
    for k, curr in enumerate(poly):
        prev = poly[k - 1]
        d0 = cross(end - start, prev - start)
        d1 = cross(end - start, curr - start)
        inside0, inside1 = d0 >= -1e-14, d1 >= -1e-14
        if inside0 != inside1:
            result.append(prev + d0 / (d0 - d1) * (curr - prev))
        if inside1:
            result.append(curr)
    return result


def intersect_area(left, right):
    poly = list(left)
    for k in range(3):
        poly = clip(poly, right[k - 1], right[k])
    if len(poly) < 3:
        return 0.0
    return abs(sum(cross(poly[k] - poly[0], poly[k+1] - poly[0])
                   for k in range(1, len(poly) - 1))) / 2


def basis(triangle, n, cell):
    verts = np.array(triangle) + cell
    ids = (verts[:, 0] % n) * n + verts[:, 1] % n
    mat = np.column_stack((np.ones(3), verts))
    gradients = np.linalg.inv(mat)[1:, :].T
    return verts, ids, gradients


def assemble(n, shift):
    size = n * n
    exact, sampled, stiff = (np.zeros((size, size)) for _ in range(3))
    for i, j in product(range(n), repeat=2):
        for solid in TRIANGLES:
            verts, indices, gradients = basis(solid, n, [i, j])
            shifted = verts + shift
            center = shifted.mean(axis=0)
            stiff[np.ix_(indices, indices)] += 0.5 * gradients @ gradients.T
            owner_count = 0
            overlap = 0.0
            for k, l in product(range(i, i+2), range(j, j+2)):
                for fluid in TRIANGLES:
                    fverts, findices, fgrad = basis(fluid, n, [k,l])
                    interaction = gradients @ fgrad.T
                    entries = np.ix_(indices, findices)
                    area = intersect_area(shifted, fverts)
                    overlap += area
                    exact[entries] += area * interaction
                    interior = all(cross(fverts[t] - fverts[t-1], center - fverts[t-1]) > 1e-13
                                   for t in range(3))
                    if interior:
                        owner_count += 1
                        sampled[entries] += 0.5 * interaction
            assert owner_count == 1 and abs(overlap - 0.5) < 2e-12
    return exact, sampled, stiff


# Symbols use edge supports and quadrature nodes in transformed coordinates.
def interpolate_power(z, shift):
    integer = floor(shift)
    frac = shift - integer
    return z**integer * (1 + frac * (z - 1))


def multiplier(s, t, z, w):
    exact = interpolate_power(z, s) * interpolate_power(w, t)
    sampled = sum(z**floor(s+u) * w**floor(t+u) for u in (1/3, 2/3)) / 2
    return exact, sampled


def symbols(x, y, shift):
    a, b = shift
    z, w = np.exp(1j*x), np.exp(1j*y)
    dx, dy = abs(z-1)**2, abs(w-1)**2
    ex, qx = multiplier(a, b-a, z*w, w)
    ey, qy = multiplier(b, a-b, z*w, z)
    return dx*ex + dy*ey, dx*qx + dy*qy, dx+dy


def check(n, shift):
    matrices = assemble(n, np.asarray(shift))
    nodes = np.indices((n,n))
    errors = np.zeros(3)
    symbol_norm = 0.
    for k, l in product(range(n), repeat=2):
        x, y = 2*pi*k/n, 2*pi*l/n
        mode = np.exp(1j * (x*nodes[0] + y*nodes[1])).ravel()
        values = symbols(x, y, shift)
        for i,(mat,value) in enumerate(zip(matrices,values)):
            errors[i] = max(errors[i],np.max(np.abs(mat @ mode - value*mode)))
        if k or l:
            symbol_norm = max(symbol_norm,abs(values[0]-values[1])/values[2])
    evals, vecs = np.linalg.eigh(matrices[2])
    whitening = vecs[:,1:] / np.sqrt(evals[1:])
    svd_norm = np.linalg.svd(whitening.T @ (matrices[0]-matrices[1]) @ whitening,
                             compute_uv=False)[0]
    assert max(errors) < 1e-11 and abs(svd_norm-symbol_norm) < 1e-11
    print(f'{n:2} {shift!s:19} {svd_norm:12.8f} {symbol_norm:12.8f} {max(errors):8.1e}')


if __name__ == '__main__':
    print('N  shift                geometric_SVD  Fourier_norm  max_symbol_residual')
    for n,shift in [(5,(0.,0.)), (5,(0.5,0.5)), (2,(0.5,0.)), (6,(0.5,0.)),
                    (5,(0.,0.5)), (5,(0.23,0.76)), (6,(0.17,0.08)),
                    (6,(0.33332,0.33332)), (6,(0.33334,0.33334)),
                    (6,(0.001,0.)), (6,(0.001,0.001))]:
        check(n,shift)
