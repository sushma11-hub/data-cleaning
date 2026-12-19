# Cleaning Log
| Problem found | How many rows | Decision | Why |
|---|---|---|---|
| Extra spaces in name/city | 6 | strip() + title() | Same person different ga kanipisthundi |
| City spelling variants Mumbai/mumbai/Bombay | 3 | All to Mumbai | Same city, 3 spellings |
| Age as text "ninety", "N/A" | 2 | to_numeric(errors=coerce) -> NaN | Number ga marchaleka pothundi |
| Impossible age 250 | 1 | Set to NaN then median | Age 250 impossible |
| Missing age | 2 | Fill with median (28) | Row delete cheyakunda save cheyali |
| Dates in 4 formats | 12 | to_datetime(dayfirst=True) | Oke format lo undali |
| Duplicate email | 4 | Keep last/recent, delete others | Same person 2 sarlu unnadu |

# Before and After Summary
| Check | Before | After |
|---|---|---|
| Rows | 12 | 8 |
| Missing age | 2 | 0 |
| Duplicate emails | 4 | 0 |
| Age range | 19 to 250 | 19 to 45 |
