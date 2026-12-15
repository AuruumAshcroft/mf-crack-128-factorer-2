# Primorial-GCD Brent Factorer

[![make.fun · u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/AuruumAshcroft/mf-crack-128-factorer-2/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/AuruumAshcroft/mf-crack-128-factorer-2/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Fast Python prime factorer for up to 128 integers below 2^62, built for the
make.fun bounty above. `main.py` reads the single file in `/input` and writes
prime factors (non-decreasing, with multiplicity) to `/output`.

Method:
- Primorial-GCD stripping: one gcd against chunk primorials of the primes
  up to 997 removes all small factors at C speed; chunks are only walked
  prime by prime when a factor is present.
- Deterministic Miller-Rabin with the seven bases proven for n < 2^64.
- Perfect-square shortcut, then Pollard-Brent with batched gcd (128 steps)
  for the hard semiprimes.
- Duplicate inputs are factored once (cache).

Verified against all four public examples (brief, edges, practice, full).
