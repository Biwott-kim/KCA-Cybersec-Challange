## Find the Flag in the Disk Image
## Type : Forensics
## Difficulty: Easy

we are given a compressed disk image (`disko-1.dd.gz`). The goal is to search through it and find a flag in the format `picoCTF{...}`.

---

### 1. Decompress the disk image

```bash
```bash  
gzip -d disko-1.dd.gz 
```


### 2. i) Mont the disk image(initial approach)

Mount the disk image in read-only mode using the loopback device.

```bash
```bash 
sudo mount -o loop,ro disko-1.dd /mnt/ctf/

```
### ii) Search for files
Explore the filesystem and locate any  files that might contain the Flag

```bash
fd . '/mnt/ctf/' | grep flag

#ie no file found

``````
### 3. Use string to search for the flag(solution)
Since the flag wasn't easily visible in the mounted filesystem, we try searching
for readable strings in the raw disk image itself.

```bash 
strings disko-1.dd | grep picoCTF
#picoCTF{1t5_ju5t_4_5tr1n9_e3408eef}

```````
### 4. Cleanup 
Unmount the disk image

```bash

sudo umount /mnt/ctf
`````


