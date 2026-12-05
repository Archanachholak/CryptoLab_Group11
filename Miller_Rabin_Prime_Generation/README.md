# Cryptographic Prime Generation Using Miller-Rabin

## Objective
Generate a probable 512-bit prime using the Miller-Rabin primality test and independently verify it.

## Generated Prime
11804847136147516237055202537257318142836470669288136297003593209802946627275492440236121839335938357984192687122588341688829371119375653759638139776371039

## Experimental Results

| Parameter | Value |
|---|---|
| Assigned bit length | 512 |
| Actual bit length | 512 |
| Candidates tested | 29 |
| Miller-Rabin rounds | 20 |
| Bases | 2, 3, ..., 21 |
| Execution time | 0.019929 seconds |
| Miller-Rabin verification | True |
| Independent SymPy verification | True |

## Verification
The generated prime has exactly 512 bits.
It passed all 20 Miller-Rabin rounds using bases 2 through 21.
The independent SymPy isprime() check also returned True.

## Conclusion
A 512-bit probable prime was successfully generated using random odd candidates and the Miller-Rabin primality test. The result was independently verified using SymPy.
