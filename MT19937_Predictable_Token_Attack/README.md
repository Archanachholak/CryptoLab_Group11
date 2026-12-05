
# Assignment 10 - Part B
## MT19937 Predictable Password Reset Token Attack

### Objective
To demonstrate why MT19937 is unsuitable for generating
cryptographically secure password reset tokens.

### Algorithm Used
MT19937 (Mersenne Twister) is a pseudorandom number generator
that produces deterministic sequences from an initial seed.

Python's built-in random module uses MT19937.

### Token Generation
1. Record the current Unix timestamp.
2. Use the timestamp as the MT19937 seed.
3. Generate 16 consecutive 8-bit outputs.
4. Combine the outputs into a 16-byte token.
5. Display the token in hexadecimal.

### Predictable Token Attack
1. The attacker observes the generated token.
2. The attacker assumes the token was generated within
   a 300-second window around the observation time.
3. Every possible timestamp is tested as a candidate seed.
4. MT19937 generates a candidate token for each seed.
5. The candidate is compared with the observed token.
6. A matching timestamp is recovered.

### Verification
The recovered timestamp is used to regenerate the token.
If both tokens match, timestamp recovery is successful.

### Why MT19937 Is Not Cryptographically Secure
- It is deterministic.
- Its output is predictable when its internal state is known.
- It is not designed to resist cryptographic attacks.
- Timestamp-based seeds have a small and predictable search space.

### Conclusion
The experiment demonstrates that timestamp-seeded MT19937
can generate predictable reset tokens. Cryptographic
applications should use a cryptographically secure random
number generator instead.
