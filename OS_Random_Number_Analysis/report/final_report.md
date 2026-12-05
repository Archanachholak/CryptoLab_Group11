# OS Random Number Generator Analysis

## 1. Objective
To generate random data using Linux /dev/urandom, OpenSSL RAND, and Windows .NET RandomNumberGenerator, and evaluate their statistical properties and cryptographic suitability.

## 2. Data Generation
Generated 1 MB (1,048,576 bytes) from each source:
- Linux: /dev/urandom
- OpenSSL: openssl rand
- Windows: .NET System.Security.Cryptography.RandomNumberGenerator (Windows cryptographic RNG)

## 3. Statistical Results

| Source | Bytes | Shannon Entropy | Byte Chi-square p | Monobit p | Lag-1 Correlation |
|---|---:|---:|---:|---:|---:|
| Linux /dev/urandom | 1048576 | 7.999818 | 0.332982 | 0.049264 | 0.000017 |
| OpenSSL RAND | 1048576 | 7.999820 | 0.373791 | 0.435416 | 0.000119 |
| Windows RNG | 1048576 | 7.999813 | 0.235482 | 0.835615 | 0.000428 |

## 4. Interpretation
All three sources have byte entropy close to the maximum of 8 bits per byte. Their byte-frequency chi-square p-values are above 0.05, so these tests do not show a significant byte-frequency deviation.

OpenSSL and Windows passed the implemented monobit and runs checks at the 0.05 significance level. Linux produced a monobit p-value of 0.049264 and a runs-test p-value of approximately 0.011156, both below 0.05. These results indicate deviations under these particular tests and should be reported rather than ignored. They do not, by themselves, prove that the Linux generator is insecure.

Lag-1 serial correlations are all close to zero, indicating very weak measured adjacent-byte linear correlation. A small number of repeated 4-byte blocks occurred in each 1 MB sample; their presence alone does not establish a weakness.

## 5. How the Generators Work
### Linux /dev/urandom
Linux exposes random bytes through the kernel random-number generator. The kernel gathers and processes environmental entropy to initialize and maintain its cryptographic random-number generation state. Applications read bytes from the /dev/urandom interface.

### OpenSSL RAND
OpenSSL provides random bytes through its RAND interface, backed by a cryptographic deterministic random bit generator (DRBG). It obtains seed material from the operating system and manages generator state and reseeding according to the OpenSSL version and configuration.

### Windows .NET RandomNumberGenerator
The .NET RandomNumberGenerator API provides cryptographically strong random bytes. On Windows, the implementation uses the operating system's cryptographic random-number facilities (CNG-backed system RNG). This is different from the ordinary System.Random class.

## 6. Comparison
All three generated samples show high byte entropy and very small measured serial correlations. OpenSSL and Windows have p-values above 0.05 for the implemented monobit and runs tests. Linux showed lower p-values for those two tests in this sample. A statistical test result depends on the sample and test assumptions; further investigation and repeated samples would be needed to understand such deviations.

## 7. Why Statistical Tests Do Not Prove Cryptographic Security
Statistical tests examine observable patterns in generated output. They do not prove that an attacker cannot predict future output, recover internal state, discover seed material, or exploit implementation flaws. A predictable generator can produce data that looks statistically random. Cryptographic security also depends on secure seeding, correct state management, reseeding, resistance to prediction and state compromise, and a sound implementation.

A p-value is not the probability that a generator is secure. A p-value above 0.05 means the test did not find sufficient evidence to reject its statistical null hypothesis at that threshold; it is not proof of randomness or security.

## 8. Conclusion
The three sources generated 1 MB samples with Shannon entropy close to 8 bits per byte. The implemented tests found some deviations in the Linux sample, while the OpenSSL and Windows samples did not show significant deviations in the reported monobit and runs tests. These tests are useful diagnostics, but cryptographic suitability must be based on the generator design, secure entropy handling, and implementation—not statistical appearance alone.
