"""Finite examples for one-way, bounded-feedback and interactive SWAP search."""
from functools import reduce
from itertools import product
from math import asin, ceil, sin, sqrt
import unittest

import numpy as np


TOL = 1e-11


def tensor(*operators):
    return reduce(np.kron, operators)


def projector(v):
    return np.outer(v, v.conj())


def swap(d):
    return np.eye(d * d).reshape((d,) * 4).swapaxes(0, 1).reshape(d * d, d * d)


def trace_first(matrix, d):
    z = len(matrix) // d
    return np.trace(matrix.reshape(d, z, d, z), axis1=0, axis2=2)


def witness(effect, d, denominator=None):
    """A is the first factor. Transpose only the A indices, without conjugation."""
    z = len(effect) // d
    pt = effect.reshape(d, z, d, z).swapaxes(0, 2).reshape(effect.shape)
    average = trace_first(effect, d) / d
    if denominator is None:
        denominator = d * d - 1
    return 2 * d * (pt - tensor(np.eye(d), average)) / denominator


def kraus(d, sign):
    """Read Kraus matrices directly from an orthogonal exchange eigenbasis."""
    basis = np.eye(d)
    for i, u in enumerate(basis):
        if sign == 1:
            yield sqrt(2 / (d + 1)) * projector(u)
        for v in basis[:i]:
            yield (np.outer(u, v) + sign * np.outer(v, u)) / sqrt(d + sign)


def random_matrix(rng, n, k):
    return rng.normal(size=(n, k)) + 1j * rng.normal(size=(n, k))


def entropy(state):
    values = np.linalg.eigvalsh(state)
    positive = values[values > 1e-14]
    return -positive @ np.log2(positive)


def design(d):
    """Weights q and vectors x. The measurement effects are d q |x><x|."""
    for x in np.eye(d):
        yield 1 / (d * (d+1)), x
    for phases in product((1, 1j, -1, -1j), repeat=d-1):
        yield d / ((d+1) * 4**(d-1)), np.array((1, *phases)) / sqrt(d)


def compress(matrix, x):
    """Take the matrix element in vector x on the first register only."""
    v = tensor(x[:, None], np.eye(len(matrix) // len(x)))
    return v.conj().T @ matrix @ v


def block_deficit(blocks):
    """Sum Tr A(log A - log q) for pairs (q, subnormalized block A)."""
    return sum(-entropy(a) - np.trace(a).real * np.log2(q) for q, a in blocks)


class SwapSearch(unittest.TestCase):
    def close(self, x, y):
        np.testing.assert_allclose(x, y, rtol=0, atol=TOL)

    def test_bell_and_wrong_denominator(self):
        for d in (2, 3, 5):
            effect = (np.eye(d * d) + swap(d)) / 2
            bell = np.eye(d).ravel() / sqrt(d)
            delta = witness(effect, d)
            self.close(bell @ delta @ bell, 1)
            self.close(trace_first(delta @ delta, d) / d, np.eye(d) / (d*d - 1))
            wrong = witness(effect, d, denominator=d*d)
            gap = bell @ wrong @ bell
            self.close(gap, 1 - 1 / (d*d))
            self.assertGreater(abs(gap - 1), TOL)

    def test_complex_effect(self):
        rng = np.random.default_rng(3721)
        z = 3
        for d in (2, 3, 5):
            n = d*z
            q, _ = np.linalg.qr(random_matrix(rng, n, n))
            effect = (q * np.linspace(0, 1, n)) @ q.conj().T
            self.assertGreater(np.max(abs(effect.imag)), 0.01)
            delta = witness(effect, d)
            # Pull back both effects separately without any partial transpose.
            direct = np.zeros_like(effect)
            for sign in (1, -1):
                ops = [tensor(a, np.eye(z)) for a in kraus(d, sign)]
                self.close(sum(k.conj().T @ k for k in ops), np.eye(n))
                direct += sign * sum(k.conj().T @ effect @ k for k in ops)
            self.close(delta, direct)
            self.assertLessEqual(np.max(abs(np.linalg.eigvalsh(delta))), 1 + TOL)

            mean = trace_first(effect, d) / d
            variance = trace_first(effect @ effect, d) / d - mean @ mean
            moment = trace_first(delta @ delta, d) / d
            self.close(moment, (2*d / (d*d - 1))**2 * variance)
            self.assertLessEqual(np.linalg.eigvalsh(moment)[-1], (d / (d*d - 1))**2 + TOL)

    def test_entropy_account(self):
        d, z = 3, 2
        # Without correlations the deficit can still equal log d.
        pure = projector(np.eye(d)[0])
        side = np.diag([0.25, 0.75])
        joint = tensor(pure, side)
        self.close(entropy(pure) + entropy(side) - entropy(joint), 0)
        self.close(np.log2(d) - entropy(joint) + entropy(side), np.log2(d))

        # Replace two inputs in sequence, keeping the reference throughout.
        rng = np.random.default_rng(513)
        x = random_matrix(rng, d*d*z, 3)
        state = x @ x.conj().T
        state /= np.trace(state)
        initial = entropy(state)
        total = 0
        for site in (0, 1):
            # Permute the two data registers to place the active one first.
            if site:
                state = state.reshape((d, d, z)*2).transpose(1, 0, 2, 4, 3, 5)
                state = state.reshape(d*d*z, d*d*z)
            side = trace_first(state, d)
            deficit = np.log2(d) - entropy(state) + entropy(side)
            ops = [tensor(a, np.eye(d*z)) for a in kraus(d, 1)]
            out = sum(k @ state @ k.conj().T for k in ops)
            self.close(trace_first(out, d), side)
            bound = 2 * tensor(np.eye(d) / d, side) - out
            self.assertGreaterEqual(np.linalg.eigvalsh(bound)[0], -TOL)
            gain = entropy(out) - entropy(state)
            self.assertGreaterEqual(gain, deficit - 1 - TOL)
            total += gain
            state = out
        self.close(total, entropy(state) - initial)
        self.assertLessEqual(total, 2*np.log2(d) + np.log2(z) + TOL)

    def test_design_and_bell_label(self):
        for d in (2, 3, 4):
            moment = sum(q * tensor(projector(x), projector(x)) for q, x in design(d))
            self.close(moment, (np.eye(d*d) + swap(d)) / (d * (d+1)))

        d = 2
        c = d**4 / (d*d-1)**2
        rho = projector(np.eye(d).ravel() / sqrt(d))
        delta = witness((np.eye(d*d) + swap(d)) / 2, d)
        h = delta @ delta
        true = false = wrong = 0
        for q, x in design(d):
            real_block = d * q * compress(rho, x)
            test = (d / c) * compress(h, x)
            self.assertLessEqual(np.linalg.eigvalsh(test)[-1], 1 + TOL)
            true += np.trace(real_block @ test)
            false += q * np.trace(trace_first(rho, d) @ test)
            # The prepared output uses the conjugate vector. The test uses x.
            wrong += np.trace(real_block @ ((d / c) * compress(h, x.conj())))
        self.close([true, false, wrong], [5/8, 3/8, 11/24])
        self.assertGreater(abs(true - wrong), TOL)

    def test_two_site_hybrids(self):
        d, k = 3, 2
        rng = np.random.default_rng(927)
        v = random_matrix(rng, d*d*k, 1).ravel()
        state = projector(v / np.linalg.norm(v))
        reference = trace_first(state, d*d)
        self.assertGreater(entropy(reference), 0.5)
        h = np.log2(2*d / (d+1))
        labels = list(design(d))

        # Apply W+ to the second site, leaving the first input and R intact.
        ops = [tensor(np.eye(d), a, np.eye(k)) for a in kraus(d, 1)]
        later = sum(a @ state @ a.conj().T for a in ops)
        # Each hybrid block stores a reference weight and the actual state
        # multiplied by the probability of the earlier labels.
        earlier = [(q, d*q * compress(state, x)) for q, x in labels]
        previous = None
        increments = []
        for i, inputs in enumerate(([(1., later)], earlier)):
            before, after = [], []
            change = 0.
            for prior, block in inputs:
                p = np.trace(block).real
                rho = block / p
                side = trace_first(rho, d)
                ops = [tensor(a, np.eye(len(side))) for a in kraus(d, 1)]
                out = sum(a @ rho @ a.conj().T for a in ops)
                measured = [(q, d*q * compress(rho, x)) for q, x in labels]
                self.close(sum(a for _, a in measured), side)
                prepared = sum(tensor(projector(x.conj()), a)
                               for (_, x), (_, a) in zip(labels, measured))
                self.close(prepared, out)

                old = np.log2(d) - entropy(out) + entropy(side)
                new = block_deficit(measured) + entropy(side)
                self.assertLessEqual(old, h + TOL)
                self.assertGreaterEqual(new, old - TOL)
                change += p * (new - old)
                before.append((prior, p*out))
                after.extend((prior*q, p*a) for q, a in measured)

            if previous is not None:
                for (q, a), (r, b) in zip(previous, before, strict=True):
                    self.close(q, r)
                    self.close(a, b)
            start = block_deficit(before) + (2-i)*np.log2(d) + entropy(reference)
            end = block_deficit(after) + (1-i)*np.log2(d) + entropy(reference)
            self.close(end - start, change)
            if i == 0:
                initial = start
            previous = after
            increments.append(change)

        self.close(sum(increments), end - initial)
        self.close(sum(a for _, a in after), reference)
        law = [(q, np.trace(a).real) for q, a in after]
        collision = sum(p*p / q for q, p in law)
        classical = sum(p * np.log2(p/q) for q, p in law)
        self.assertLessEqual(np.log2(collision), 2*h + TOL)
        self.assertLessEqual(classical, np.log2(collision) + TOL)
        self.assertLessEqual(end - classical, np.log2(k) + TOL)

    def test_subset_inversion(self):
        # The exact OR effect rejects only the all-symmetric sector.
        n, d = 3, 2
        sym = (np.eye(d*d) + swap(d)) / 2
        effect = np.eye(d**(2*n)) - tensor(*([sym] * n))
        axes = list(range(4*n))
        for b in range(1, 2*n, 2):
            axes[b], axes[b + 2*n] = axes[b + 2*n], axes[b]
        pt = effect.reshape((d,) * (4*n)).transpose(axes).reshape(effect.shape)

        bell = np.eye(d).ravel() / sqrt(d)
        orthogonal = np.eye(d*d)[1]
        h = []
        for subset in range(1 << n):
            v = tensor(*(bell if subset & (1 << i) else orthogonal for i in range(n)))
            h.append(v @ pt @ v)
            self.close(pt @ v, h[-1] * v)
        bound = max(abs(x) for x in h)
        self.close(bound, max(abs(np.linalg.eigvalsh(pt))))
        for s in range(1 << n):
            count = s.bit_count()
            scaled = sum((-1)**(count - t.bit_count()) * value
                         for t, value in enumerate(h) if t & s == t)
            coefficient = scaled / d**count
            self.close(coefficient, int(s == 0) - 2**(-n))
            self.assertLessEqual(abs(coefficient), bound * (2/d)**count + TOL)

    def test_finite_search(self):
        for n in range(1, 65):
            length = ceil(2 * sqrt(n))
            for m in range(n + 1):
                # Start with the first m positions marked and evolve every amplitude.
                amplitudes = np.ones(n) / sqrt(n)
                successes = []
                for _ in range(length):
                    successes.append(amplitudes[:m] @ amplitudes[:m])
                    amplitudes[:m] *= -1
                    amplitudes = 2*amplitudes.mean() - amplitudes
                average = np.mean(successes)
                if m in (0, n):
                    self.close(average, m/n)
                else:
                    theta = asin(sqrt(m/n))
                    self.close(average, 0.5 - sin(4*length*theta)/(4*length*sin(2*theta)))
                if 0 < m <= n/2:
                    self.assertGreater(average, 0.4)
                miss = ((1 - m/n) * (1 - average))**6
                if m:
                    self.assertLess(miss, 0.1)
                else:
                    self.close(miss, 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
