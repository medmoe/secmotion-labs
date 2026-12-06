# Worked answers

The passwords are random strings from the project's code, never written out: the lab is about what the table gives away, not about guessing.

## 1. Who shares a password, visibly

| Row | User | Scheme | Visibly shared? | Why |
|---|---|---|---|---|
| 1 | alice | SHA-256, no salt | yes | same hash as row 3, no salt: same password. The attacker learns it for free. |
| 2 | bob | SHA-256, no salt | no | its hash appears nowhere else. (It does share a password with row 8, but row 8's own salt and PBKDF2 hide that.) |
| 3 | carol | SHA-256, no salt | yes | same hash as row 1, no salt: same password. |
| 4 | dave | SHA-256 + site salt | yes | same salt and same hash as row 5. One salt for the whole site is no salt between customers: identical passwords still give identical hashes. |
| 5 | erin | SHA-256 + site salt | yes | same salt and same hash as row 4: same password. |
| 6 | frank | SHA-256 + own salt | no | it actually has alice's password, but its own salt makes its hash unique: you can't tell. That is what a salt is for. |
| 7 | grace | PBKDF2 + own salt | no | unique salt, unique hash: nothing to see. |
| 8 | heidi | PBKDF2 + own salt | no | it has bob's password, but its own salt hides it. |

## 2. Precomputed tables, row by row

| Row | Scheme | A table? | Why |
|---|---|---|---|
| 1 | SHA-256, no salt | ready-made table works | a plain SHA-256 is the same on every site: a table built years ago, for anyone, already covers it. |
| 2 | SHA-256, no salt | ready-made table works | a plain SHA-256 is the same on every site: a table built years ago, for anyone, already covers it. |
| 3 | SHA-256, no salt | ready-made table works | a plain SHA-256 is the same on every site: a table built years ago, for anyone, already covers it. |
| 4 | SHA-256 + site salt | only a table made for this site | the site salt is stored right in the table, so the attacker builds one table for this salt and it covers every customer at once. Costly once, then cheap. |
| 5 | SHA-256 + site salt | only a table made for this site | the site salt is stored right in the table, so the attacker builds one table for this salt and it covers every customer at once. Costly once, then cheap. |
| 6 | SHA-256 + own salt | no table: row by row | its own random salt: a table would have to be built for this one row, which is slower than just guessing it. Precomputation is dead; only guessing is left. |
| 7 | PBKDF2 + own salt | no table: row by row | its own random salt: a table would have to be built for this one row, which is slower than just guessing it. Precomputation is dead; only guessing is left. |
| 8 | PBKDF2 + own salt | no table: row by row | its own random salt: a table would have to be built for this one row, which is slower than just guessing it. Precomputation is dead; only guessing is left. |

## 3. The arithmetic

- Rows 1–3 together: 10,000,000 ÷ 1,377,186 a second ≈ **7.3 s**. Each guess is hashed once and compared with all three rows (and with every other unsalted row in the leak).
- Row 6 alone: also ≈ **7.3 s**. A salt doesn't make a guess any slower; it stops the work being shared, so every salted row costs a full pass of its own.
- Row 7 alone: 10,000,000 × 0.4123 s = 4,123,000 s ≈ **47.7 days**, for one customer. That is the slow hash's job.

## The fix, per row

| Row | Fix |
|---|---|
| 1 | re-hash with PBKDF2 (or Argon2id / bcrypt) and its own salt at the next login; until then, wrap the old hash: PBKDF2(old hash, new salt), and unwrap at login. |
| 2 | re-hash with PBKDF2 (or Argon2id / bcrypt) and its own salt at the next login; until then, wrap the old hash: PBKDF2(old hash, new salt), and unwrap at login. |
| 3 | re-hash with PBKDF2 (or Argon2id / bcrypt) and its own salt at the next login; until then, wrap the old hash: PBKDF2(old hash, new salt), and unwrap at login. |
| 4 | re-hash with PBKDF2 (or Argon2id / bcrypt) and its own salt at the next login; until then, wrap the old hash: PBKDF2(old hash, new salt), and unwrap at login. |
| 5 | re-hash with PBKDF2 (or Argon2id / bcrypt) and its own salt at the next login; until then, wrap the old hash: PBKDF2(old hash, new salt), and unwrap at login. |
| 6 | re-hash with PBKDF2 (or Argon2id / bcrypt) and its own salt at the next login; until then, wrap the old hash: PBKDF2(old hash, new salt), and unwrap at login. |
| 7 | already right: keep it. |
| 8 | already right: keep it. |

And the pepper from the video: one secret key in a vault, mixed into every hash, so a stolen table alone isn't enough.
