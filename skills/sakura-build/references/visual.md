# Verify a visual change

- Decide whether the goal is exact parity or a redesign with preserved interactions. Identify the trusted target and representative empty, populated, loading and error states.
- Freeze baseline captures, fonts, scale, viewport, theme, data and motion conditions before editing. Define allowable differences and genuinely dynamic regions up front. Keep original captures intact.
- Reopen the same entry and reproduce each state. For parity, compare aligned captures numerically and inspect the changed regions. For redesign, check content hierarchy, reachability, overflow, focus order and the intended interactions at supported sizes.
- Keep baseline, result and difference artifacts with their settings. Missing baseline or mismatched environments leave equivalence unproved. Replacing a baseline requires a reason and a separate review.
