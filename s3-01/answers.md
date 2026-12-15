# Worked answers

Every line was run for real: before 21:00 through the vulnerable login (input pasted into the SQL text), after it through the safe one (`?` placeholders), on an in-memory SQLite database of made-up customers.

## 1. The injection attempts

| Line | Time | Username typed | Attempt? | Why |
|---|---|---|---|---|
| 1 | 20:02 | `alice` | no | an ordinary login. |
| 2 | 20:05 | `bob` | no | an ordinary login with a wrong password. |
| 3 | 20:06 | `bob` | no | an ordinary login. |
| 4 | 20:11 | `'` | yes | a lone apostrophe: the classic first probe. It ends the quoted data early, to see if the site breaks. |
| 5 | 20:12 | `' OR 1=1 --` | yes | the textbook `' OR 1=1 --`: close the quote, add a condition that's always true, comment out the rest. |
| 6 | 20:14 | `alice' --` | yes | `alice' --`: close the quote after a real username and comment out the password check. |
| 7 | 20:20 | `o'brien` | no | a real customer, O'Brien, whose name has an apostrophe. Not an attack: the vulnerable code broke on their name (500). |
| 8 | 20:31 | `admin` | no | a wrong admin password: worth watching (guessing?), but the input is plain data. |
| 9 | 20:40 | `alice` | no | an ordinary login. |
| 10 | 21:04 | `o'brien` | no | a real customer, O'Brien, whose name has an apostrophe. Not an attack: after the fix they log in normally. |
| 11 | 21:15 | `'` | yes | a lone apostrophe: the classic first probe. It ends the quoted data early, to see if the site breaks. After 21:00 it got nowhere. |
| 12 | 21:16 | `' OR 1=1 --` | yes | the textbook `' OR 1=1 --`: close the quote, add a condition that's always true, comment out the rest. After 21:00 it got nowhere. |
| 13 | 21:17 | `alice' --` | yes | `alice' --`: close the quote after a real username and comment out the password check. After 21:00 it got nowhere. |
| 14 | 21:30 | `carol` | no | an ordinary login. |
| 15 | 21:42 | `dave` | no | an ordinary login with a wrong password. |

## 2. What the text did to the query

| Line | Username typed | Result | Effect | Why |
|---|---|---|---|---|
| 4 | `'` | 500 server error | broke the query: syntax error | the apostrophe closed the quoted data early and left the rest of the SQL broken: a syntax error, and a 500. |
| 5 | `' OR 1=1 --` | 302 → /account as admin | made the WHERE true for every row | `OR 1=1` is true on every row, so the query returned all 11 customers, and the app logged in as the first one: admin. |
| 6 | `alice' --` | 302 → /account as alice | cut off the password check | `--` turned the password check into a comment: one row back, alice, with no password. |
| 7 | `o'brien` | 500 server error | broke the query: syntax error | the apostrophe in the name closed the data early: a syntax error. A real customer, locked out by the same bug, which is why the fix can't be "block apostrophes". |
| 10 | `o'brien` | 302 → /account as o'brien | nothing: kept as plain data | with a placeholder, o'brien is just a name: they log in (line 7 failed on the same input). |
| 11 | `'` | 200 login failed | nothing: kept as plain data | after 21:00 the input goes in through a placeholder: the database looks for a user literally called that, finds none, and nothing runs as code. |
| 12 | `' OR 1=1 --` | 200 login failed | nothing: kept as plain data | after 21:00 the input goes in through a placeholder: the database looks for a user literally called that, finds none, and nothing runs as code. |
| 13 | `alice' --` | 200 login failed | nothing: kept as plain data | after 21:00 the input goes in through a placeholder: the database looks for a user literally called that, finds none, and nothing runs as code. |

## 3. The snippets

| Snippet | `' OR 1=1 --` | `o'brien` | Verdict | Why |
|---|---|---|---|---|
| A `find_user_a` | 11 rows | OperationalError | injectable | an f-string pastes the input into the SQL text: `' OR 1=1 --` returned all 11 rows, and o'brien is a syntax error. |
| B `find_user_b` | 11 rows | OperationalError | injectable | `%s` here is Python's string formatting, not a placeholder: the text is pasted in before the database sees it. Same result as A: 11 rows. |
| C `find_user_c` | 0 rows | 1 row | safe | `?` placeholders: the query and the data travel apart. `' OR 1=1 --` found 0 rows and o'brien logged in. |
| D `find_user_d` | 0 rows | 0 rows | blocks these inputs, but breaks real names | with every quote removed, these inputs can't close the quoted data here (0 rows), but o'brien becomes obrien and can't log in. And it fixes one database's quoting rules, not the mix of code and data: OWASP calls escaping a last resort. |
| E `list_customers_e` | sorted by username | sorted by username | safe | an f-string that's safe: a column name can't be a placeholder (the video's Going Deeper), so it's checked against a fixed list first. Anything else becomes "username". |

Ship C and E. D stops these three inputs but turns customers away; A and B are the bug from the video.

## After the log: what the bakery still has to do

- The fix closed the hole at 21:00, but two sessions opened through it are still there: admin (line 5) and alice (line 6). Log them out, and check what admin did between 20:12 and 21:00.
- Tell alice someone was in their account. O'Brien (line 7) was turned away by the bug: an apology is owed, not a filter.
- Line 4's 500 is what the video's cold open showed: the error may have shown the query. Generic error pages, and least privilege so the login code can read the users table only.
