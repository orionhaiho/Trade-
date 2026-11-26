"""Kiểm tra độc lập lời giải hai đề thi cũ S6 (2017–18) và S7 (2023–24) và các biến thể.
Chạy: python3 verify_exams.py   (cần networkx cho phần không dùng; chỉ dùng thư viện chuẩn + boolmin)"""
import itertools, math
from fractions import Fraction as Fr
from boolmin import minimal_covers, term
R = []
def check(tag, desc, cond):
    R.append(bool(cond)); print(("[OK]  " if cond else "[FAIL]"), tag, desc)
imp = lambda a, b: (not a) or b
B = (0, 1)
check("LOG-03-E03", "¬(p∨q)∨((¬p∧q)∨¬q) ⇔ ¬(q∧p)", all(((not (p or q)) or (((not p) and q) or (not q))) == (not (q and p)) for p in B for q in B))
check("LOG-03-E03", "Biến thể ¬(p∧q)∧((¬p∨q)∧¬q) ⇔ ¬(p∨q)", all(((not (p and q)) and (((not p) or q) and not q)) == (not (p or q)) for p in B for q in B))
check("LOG-04-E04", "[q∧(t→p)∧((p∧q)→s)]→(t→s) hằng đúng", all(imp(q and imp(t, p) and imp(p and q, s), imp(t, s)) for p, q, s, t in itertools.product(B, repeat=4)))
check("LOG-04-E04", "Bỏ q: phản ví dụ t=p=1,q=0,s=0", imp(1, 1) and imp(1 and 0, 0) and not imp(1, 0))
check("LOG-04-E05", "(p∧q)→r, r→s, ¬s ⊢ ¬p∨¬q", all(imp(imp(p and q, r) and imp(r, s) and not s, (not p) or (not q)) for p, q, r, s in itertools.product(B, repeat=4)))
check("LOG-04-E05", "Kết luận ¬p sai: p=1,q=0,r=0,s=0", imp(1 and 0, 0) and imp(0, 0) and (not 0) and not (not 1))
subsets = lambda N, k: list(itertools.combinations(range(1, N + 1), k))
check("CNT-04-E02", "C(12,6)=924; min=4: 56; max=9: 56; min≥4: 84",
      len(subsets(12, 6)) == 924 and sum(min(A) == 4 for A in subsets(12, 6)) == 56 and sum(max(A) == 9 for A in subsets(12, 6)) == 56 and sum(min(A) >= 4 for A in subsets(12, 6)) == 84)
check("CNT-04-E03", "C(10,4)=210; min=3: 35; min>3: 35", len(subsets(10, 4)) == 210 and sum(min(A) == 3 for A in subsets(10, 4)) == 35 and sum(min(A) > 3 for A in subsets(10, 4)) == 35)
check("SET-02-E02", "|P(S)|=2^n và số tập con cỡ chẵn = 2^(n-1) (n≤10)",
      all(sum(1 for k in range(n + 1) for _ in itertools.combinations(range(n), k)) == 2 ** n for n in range(11))
      and all(sum(math.comb(n, k) for k in range(0, n + 1, 2)) == 2 ** (n - 1) for n in range(1, 11)))
a = [Fr(1), Fr(0)]
for n in range(2, 14): a.append(a[n - 2] / 4)
check("REC-02-E04", "a_n=(1/2)[(1/2)^n+(-1/2)^n]", all(a[n] == Fr(1, 2) * (Fr(1, 2) ** n + Fr(-1, 2) ** n) for n in range(14)))
for a1, c1, c2 in ((Fr(1, 2), Fr(1), Fr(0)), (Fr(1), Fr(3, 2), Fr(-1, 2))):
    b = [Fr(1), a1]
    for n in range(2, 14): b.append(b[n - 2] / 4)
    check("REC-02-E04", f"Biến thể a1={a1}: C1={c1}, C2={c2}", all(b[n] == c1 * Fr(1, 2) ** n + c2 * Fr(-1, 2) ** n for n in range(14)))
s = [3]
for n in range(1, 20): s.append(2 * s[-1])
check("REC-02-E05", "a_n=3·2^n", all(s[n] == 3 * 2 ** n for n in range(20)))
s = [3]
for n in range(1, 20): s.append(2 * s[-1] + 1)
check("REC-02-E05", "Biến thể a_n=2a_{n-1}+1, a0=3 ⇒ 4·2^n−1", all(s[n] == 4 * 2 ** n - 1 for n in range(20)))
cnt00 = lambda n: sum(1 for x in itertools.product('01', repeat=n) if '00' in ''.join(x))
no00 = lambda n: 2 ** n - cnt00(n)
check("REC-01-E04", "b1=0,b2=1,b_n=b_{n-1}+b_{n-2}+2^{n-2}; b_n=2^n−x_n",
      cnt00(1) == 0 and cnt00(2) == 1 and all(cnt00(n) == cnt00(n - 1) + cnt00(n - 2) + 2 ** (n - 2) for n in range(3, 15))
      and all(no00(n) == no00(n - 1) + no00(n - 2) for n in range(3, 15)))
check("REC-01-E05", "s_n=2s_{n-1}, s0=1; tập con khác rỗng t_n=2t_{n-1}+1, t1=1",
      all(2 ** n == 2 * 2 ** (n - 1) for n in range(1, 20)) and all((2 ** n - 1) == 2 * (2 ** (n - 1) - 1) + 1 for n in range(2, 20)))
Aset = [2, 6, 10, 14, 18]
U = range(1, 2000)
lb = [x for x in U if all(a % x == 0 for a in Aset)]; ub = [x for x in U if all(x % a == 0 for a in Aset)]
check("POS-04-E02", "min=2, không max, tối đại {10,14,18}, inf=2, sup=630",
      [m for m in Aset if all(a % m == 0 for a in Aset)] == [2] and [m for m in Aset if all(m % a == 0 for a in Aset)] == []
      and [m for m in Aset if not any(b != m and b % m == 0 for b in Aset)] == [10, 14, 18]
      and [x for x in lb if all(x % y == 0 for y in lb)] == [2] and [x for x in ub if all(y % x == 0 for y in ub)] == [630])
X = 'abc'
P = [frozenset(c) for k in range(4) for c in itertools.combinations(X, k)]
def bounds(M):
    lo = [S for S in P if all(S <= m for m in M)]; hi = [S for S in P if all(m <= S for m in M)]
    inf = [S for S in lo if all(T <= S for T in lo)]; sup = [S for S in hi if all(S <= T for T in hi)]
    least = [m for m in M if all(m <= n for n in M)]; great = [m for m in M if all(n <= m for n in M)]
    return least, great, inf, sup
M = [frozenset('b'), frozenset('c'), frozenset('bc')]
check("POS-04-E03", "nhỏ nhất: không; lớn nhất {b,c}; inf ∅; sup {b,c}", bounds(M) == ([], [frozenset('bc')], [frozenset()], [frozenset('bc')]))
check("POS-04-E03", "Biến thể {{a,b},{b,c}}: inf {b}, sup {a,b,c}", bounds([frozenset('ab'), frozenset('bc')]) == ([], [], [frozenset('b')], [frozenset('abc')]))
check("POS-01-E02", "| phản xứng trên Z+ (1..60), không trên Z", all(not (b % a == 0 and a % b == 0 and a != b) for a in range(1, 61) for b in range(1, 61)) and (3 % -3 == 0 and -3 % 3 == 0))
# BOO-05-E01: kiểm tính chất trên hai đại số Bool cụ thể
check("BOO-05-E01", "B={0,1}: x∨y=0 ⇒ x=y=0; đối ngẫu x∧y=1 ⇒ x=y=1", all((x, y) == (0, 0) for x in B for y in B if (x | y) == 0) and all((x, y) == (1, 1) for x in B for y in B if (x & y) == 1))
PS = [frozenset(c) for k in range(4) for c in itertools.combinations((1, 2, 3), k)]
check("BOO-05-E01", "P({1,2,3}) với ∪,∩: A∪B=∅ ⇒ A=B=∅; hấp thụ, thống trị, bù duy nhất",
      all(A == B == frozenset() for A in PS for B in PS if not (A | B))
      and all(A & (A | B) == A for A in PS for B in PS) and all(A & frozenset() == frozenset() for A in PS)
      and all(Bv == frozenset({1, 2, 3}) - A for A in PS for Bv in PS if (A | Bv) == frozenset({1, 2, 3}) and not (A & Bv)))
N = lambda v: 1 - v
f = lambda x, y, z, t: (N(z) & ((x & N(y)) | (y & t))) | (y & ((x & N(z)) | (N(x) & z)))
ones = {v for v in itertools.product(B, repeat=4) if f(*v)}
Pr, covers = minimal_covers(ones, 4)
got = sorted(sorted(term(m, 'xyzt') for m, _ in c) for c in covers)
check("BOO-03-E06", "7 ô; tối tiểu xz̄∨x̄yz∨x̄yt và xz̄∨x̄yz∨yz̄t", len(ones) == 7 and got == sorted([sorted(["xz'", "x'yz", "x'yt"]), sorted(["xz'", "x'yz", "yz't"])]))
print("\nTỔNG:", sum(R), "/", len(R), "kiểm tra đạt")
