## Crack hashed passwords
## Type: Cryptography
## Difficulty: Easy

We are series of challenges where we have to crack  hashes.

### 1. Connect to server
```bash
nc verbal-sleep.picoctf.net 49702

```
### 2. Cracking hashes

### a). First hash
We are presented with the first hash to crack 482c811da5d5b4bc6d497ffa98491e38

### i) Identify hash type    
Use hash identifier to identify hash type
```bash

echo "482c811da5d5b4bc6d497ffa98491e38" | hashid
#hash type MD5
```

### ii) john the ripper
Use john the ripper to crack the hashes.
```bash

john --format=raw-md5 --wordlist=rockyou.txt hash.txt
#password : password123
```

### b). Second hash
### i) Identify hash type
```bash

echo "b7a875fc1ea228b9061041b7cec4bd3c52ab3ce3" | hashid
#SHA-1
```

### ii) crack hash

```bash
john --format=raw-sha1 --wordlist=rockyou.txt hash2.txt
#password : letmein
```

### c). Third hash
### i) Identify hash type

```bash
echo "916e8c4f79b25028c9e467f1eb8eee6d6bbdff965f9928310ad30a8d88697745" | hashid
#SHA-256
```

### ii) crack the hash

```bash
john --format=raw-sha256 --wordlist=rockyou.txt hash3.txt
#password : qwerty098
```


