### Prefix Sum & Difference Array

#### Core idea

Prefix sums and difference arrays help process cumulative changes efficiently.

**Prefix Sum**
- Maintains a running total of values.
- Allows us to calculate cumulative sums efficiently.
- Instead of repeatedly summing a range, we can use previously computed cumulative sums.

```py
prefix = 0
arr = [10, 20, 30, 40, 50]

# After sum
arr = [10, 30, 60, 100, 150]
```

**Difference Array**
- Useful when multiple updates affect defined intervals of an array.
- Instead of applying an update to each element within an interval for each iteration, record the changes at its boundaries.
- Use a prefix sum afterwards to reconstruct the final values.

#### Boundary rule

For an interval `[start, end]`:

- If the end is **inclusive**: 
  - `diff[start] += value`
  - `diff[end + 1] -= value`

- If the end is **exclusive**:
  - `diff[start] += value`
  - `diff[end] -= value`

#### When to recognise this pattern

When a problem involves:
- Multiple updates over ranges or intervals.
- Repeatedly adding or subtracting values across a defined range.
- Computing the final value of each position after several overlapping updates.

Think: **Can I record the changes at the boundaries and reconstruct the result with a prefix sum instead of updating every element repeatedly?**