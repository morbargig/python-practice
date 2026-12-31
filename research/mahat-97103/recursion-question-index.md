# Recursion question index

Each entry is a short summary. The original wording stays on the source paper.

Points are the points printed on the accessed paper, or on the secondary page when the full paper was not opened.

## 2023 summer A, question 12

- Source: https://www.guyai.co.il/bagrut/mahat/pdf/97103/2023-summer-a-questions.pdf
- Paper text accessed: yes, secondary host
- Score: 11
- Functions: three recursive functions, plus a helper named on the paper
- Parameters: one integer; two integers; three integers
- Base case: `num == 0`; `num1 < num2`; a matching remainder
- Recursive case: drop one digit with integer division
- Data: integers
- Skills: trace, explain, give an example
- Summary: one function builds a power of ten from the digit count. Two functions test whether the digits of one number appear as a consecutive block inside another number.

## 2023 summer B, question 12

- Source: https://www.guyai.co.il/bagrut/mahat/pdf/97103/2023-summer-b-questions.pdf
- Paper text accessed: yes, secondary host
- Score: 11
- Functions: two wrappers and two recursive helpers
- Parameters: integer and a counter; list with two indexes
- Base case: one digit; equal indexes
- Recursive case: drop a digit; move one index
- Data: positive integers and a list
- Skills: trace, explain, decide whether a returned value is possible
- Summary: one function measures the longest run of equal neighboring digits. The second function returns one list value chosen by comparing that measure from both ends.

## 2024 spring A, question 14

- Source: https://ntaydodxltkyhqfojjzs.supabase.co/storage/v1/object/public/exam-sources/mahat_cs_python/2024_spring_a.pdf
- Secondary paraphrase: https://mahat.targel.co.il/software/python-97103/exams/2024-spring-a/question-14
- Paper text accessed: yes, secondary host
- Score: 11
- Functions: two recursive functions
- Parameters: a list; the second function also uses the first
- Base case: list length 1
- Recursive case: recurse on a slice, then compare or rebuild
- Data: list of integers
- Skills: trace, explain
- Summary: one function returns the index of a minimum value. The other rebuilds a new list while changing values in list copies.

## 2024 spring B, question 14

- Source: https://ntaydodxltkyhqfojjzs.supabase.co/storage/v1/object/public/exam-sources/mahat_cs_python/2024_spring_b.pdf
- Paper text accessed: yes, secondary host
- Score: 11
- Functions: two recursive functions
- Parameters: sorted list, target, flag; sorted list, target, count, two indexes
- Base case: short slice; index limits
- Recursive case: drop one end of a slice, or move one of two indexes
- Data: sorted list of integers
- Skills: trace printed pairs, explain, decide whether a count is possible
- Summary: both functions walk a sorted list from the ends and print pairs that meet a sum or difference condition.

## 2024 summer A, question 14

- Source: https://ntaydodxltkyhqfojjzs.supabase.co/storage/v1/object/public/exam-sources/mahat_cs_python/2024_summer_a.pdf
- Paper text accessed: yes, secondary host
- Score: 11
- Functions: two recursive functions
- Parameters: list, begin index, end index
- Base case: `begin < end` fails
- Recursive case: move `begin` by 1; one function writes before the recursive call, the other writes after
- Data: list of integers
- Skills: trace a changed list, reconstruct the original list, explain
- Summary: both functions replace each value by a difference with the next value. The write order changes the result.

## 2024 summer B, question 14

- Source: https://ntaydodxltkyhqfojjzs.supabase.co/storage/v1/object/public/exam-sources/mahat_cs_python/2024_summer_b.pdf
- Secondary paraphrase: https://mahat.targel.co.il/software/python-97103/exams/2024-summer-b/question-14
- Paper text accessed: yes, secondary host
- Score: 11
- Functions: two wrappers and two recursive helpers
- Parameters: integer and a candidate divisor; list and two indexes
- Base case: divisor equals the number; indexes meet
- Recursive case: next divisor; move the left or right index
- Data: positive integers and a list
- Skills: predict returned values, trace, explain
- Summary: one function counts divisors. The other returns one list value by comparing those counts from both ends.

## 2025 summer A, question 7

- Source: https://ntaydodxltkyhqfojjzs.supabase.co/storage/v1/object/public/exam-sources/mahat_cs_python/2025_summer_a.pdf
- Paper text accessed: yes, secondary host
- Score: 15
- Functions: four functions; two of them are recursive
- Parameters: integer; integer with sum and count; list and pivot index; list, helper list, and three indexes
- Base case: number becomes 0; list index reaches the length
- Recursive case: drop a digit; move the list index and one write index
- Data: integers and lists
- Skills: trace, give an example, explain, decide whether a call can fail
- Summary: one pair of functions returns a digit average. The other pair writes a new list by comparing each digit average with one chosen element.

## 2025 summer A, question 10

- Source: https://ntaydodxltkyhqfojjzs.supabase.co/storage/v1/object/public/exam-sources/mahat_cs_python/2025_summer_a.pdf
- Paper text accessed: yes, secondary host
- Score: 17
- Functions: two wrappers; one helper uses a loop; one helper is recursive
- Parameters: list and a shift; list and two indexes; list, shift, and index
- Base case: index reaches the length
- Recursive case: save a value, recurse, then write on the way back
- Data: list of integers
- Skills: trace a changed list, reconstruct the original list, explain
- Summary: one path reverses slices with a loop. The recursive path rotates the list and writes after the recursive call, so earlier reads stay intact.

## 2026 spring A, question 10

- Source: https://ntaydodxltkyhqfojjzs.supabase.co/storage/v1/object/public/exam-sources/mahat_cs_python/2026_spring_a.pdf
- Paper text accessed: yes, secondary host
- Score: 17
- Functions: three recursive functions; the parts are independent
- Parameters: two positive integers and a running power; integer and a candidate root; integer
- Base case: power equals or passes the target; square test; number is not greater than 0
- Recursive case: multiply the running power; decrease the candidate; drop a digit
- Data: integers
- Skills: trace, give an example, explain, predict printed output
- Summary: one function tests whether one number is a power of another. One function tests a perfect square. One function prints digits and calls itself twice.

## 2026 spring B, question 10

- Source: https://ntaydodxltkyhqfojjzs.supabase.co/storage/v1/object/public/exam-sources/mahat_cs_python/2026_spring_b.pdf
- Paper text accessed: yes, secondary host
- Score: 17
- Functions: two wrappers and two recursive helpers
- Parameters: positive integer and previous digit; list and two indexes
- Base case: one digit; remaining number 0; indexes no longer in order
- Recursive case: drop a digit; move left, move right, or swap and move both
- Data: positive integers and a list
- Skills: trace, give examples, explain
- Summary: one function tests whether digits fall from left to right. The other rearranges the original list by that test.

## 2026 summer A, question 10

- Source: https://www.guyai.co.il/bagrut/mahat/pdf/97103/2026-summer-a-questions.pdf
- Secondary paraphrase: https://mahat.targel.co.il/software/python-97103/exams/2026-summer-a/question-10
- Paper text accessed: yes, secondary host
- Score: 17
- Functions: two given functions, then a written recursive function
- Parameters: integer and a running difference; list and index
- Base case: number becomes 0; index reaches the length; one-digit wrapper case
- Recursive case: drop a digit; recurse first, then keep a larger matching value
- Data: positive integers and a list
- Skills: trace, explain, write a recursive function
- Summary: a helper compares alternating digit sums. A list walk returns the largest value that passes that test. The last part asks for a recursive all-values check.

## 2026 summer B, question 10

- Source: https://mahat.targel.co.il/software/python-97103/exams/2026-summer-b/question-10
- Paper text accessed: no. This entry is secondary and unverified against a full paper.
- Score: 17 on the secondary page
- Functions: one recursive function, one wrapper, one recursive helper
- Parameters: integer; list and two indexes
- Base case: number becomes 0; indexes cross; one remaining index
- Recursive case: drop a digit; move both indexes inward
- Data: integers and a list
- Skills: trace, give an example, explain
- Summary: the secondary page describes a digit score and a two-index list check that compares scores from both ends.

## Count

- Recursion questions from opened papers: 11
- Extra recursion question from a secondary page only: 1
- Total identified recursion questions: 12, of which 1 is unverified against a full paper
