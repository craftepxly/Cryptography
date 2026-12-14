## Execution

```
$ nc xebec.cylabacademy.net 15449
Welcome!! Looking For the Secret?

We have identified a hash: 482c811da5d5b4bc6d497ffa98491e38
Enter the password for identified hash: password123
Correct! You've cracked the MD5 hash with no secret found!

Flag is yet to be revealed!! Crack this hash: b7a875fc1ea228b9061041b7cec4bd3c52ab3ce3
Enter the password for the identified hash: letmein
Correct! You've cracked the SHA-1 hash with no secret found!

Almost there!! Crack this hash: 916e8c4f79b25028c9e467f1eb8eee6d6bbdff965f9928310ad30a8d88697745
Enter the password for the identified hash: qwerty098
Correct! You've cracked the SHA-256 hash with a secret found.
The flag is: academy{UseStr0nG_h@shEs_&PaSswDs!_0fef0e3f}
```

[CrackStation](https://crackstation.net/)

## Result

| | |
|---|---|
| Hash 1 | MD5 (32 hex chars) → `password123` |
| Hash 2 | SHA-1 (40 hex chars) → `letmein` |
| Hash 3 | SHA-256 (64 hex chars) → `qwerty098`, unlocks the secret |
| Vulnerability type | Weak/common passwords hashed with fast, unsalted digests, reversible via public lookup tables |
| Transactions needed | 1 connection, 3 correct answers submitted in order |

## Flag

```
academy{UseStr0nG_h@shEs_&PaSswDs!_0fef0e3f}
```
