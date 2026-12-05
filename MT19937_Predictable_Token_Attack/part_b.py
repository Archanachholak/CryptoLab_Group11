
import random
import time


# Generate a 16-byte token using MT19937
def generate_token(seed):
    rng = random.Random(seed)

    token = bytes(rng.getrandbits(8) for _ in range(16))

    return token


# PART B - TOKEN GENERATION
print("=" * 60)
print("PART B: PREDICTABLE PASSWORD RESET TOKEN ATTACK")
print("=" * 60)

# Record current Unix timestamp
T = int(time.time())

# Generate token using timestamp as seed
original_token = generate_token(T)

print("\n[1] TOKEN GENERATION")
print("Unix Timestamp (T):", T)
print("Generated Reset Token:", original_token.hex())


# PART B - ATTACK SIMULATION
print("\n[2] TOKEN PREDICTION ATTACK")

# Simulate attacker's current observation time
attacker_now = int(time.time())

# Attacker searches timestamps within +/- 300 seconds
start_time = attacker_now - 300
end_time = attacker_now + 300

print("Search Start:", start_time)
print("Search End:", end_time)

candidates_tested = 0
recovered_timestamp = None

# Brute-force timestamp candidates
for candidate in range(start_time, end_time + 1):

    candidates_tested += 1

    candidate_token = generate_token(candidate)

    if candidate_token == original_token:
        recovered_timestamp = candidate
        break


# Display attack results
print("\n[3] ATTACK RESULTS")
print("Total Candidates Tested:", candidates_tested)

if recovered_timestamp is not None:

    print("Recovered Timestamp:", recovered_timestamp)

    # Regenerate token using recovered timestamp
    recovered_token = generate_token(recovered_timestamp)

    print("Recovered Token:", recovered_token.hex())

    # Verify recovered token
    print("\n[4] VERIFICATION")

    if recovered_token == original_token:
        print("SUCCESS: Token Matched!")
        print("Original Token :", original_token.hex())
        print("Recovered Token:", recovered_token.hex())
        print("Timestamp Recovery Successful!")

    else:
        print("Verification Failed!")

else:
    print("No matching timestamp found.")
    print("Try increasing the search interval.")

print("\n" + "=" * 60)
print("PROGRAM EXECUTION COMPLETED")
print("=" * 60)
