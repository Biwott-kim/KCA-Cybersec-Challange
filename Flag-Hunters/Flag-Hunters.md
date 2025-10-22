## Flag Hunters
## Type : Reverse Engineering
## Difficulty : Easy

You are provided with source code of a python program (running on the remote server) which is  lyric reader that processes song lyrics with special control tokens.
The program prepends a secret introduction containing the flag to the song lyrics, but never displays it during normal execution.

### Initial code analysis
- The secret_intro variable contains the flag but not printed.
- The 'CROWD' prompt allows us to input and influence the program flow

The reader() function processes these special tokens:
REFRAIN: Jumps to the refrain section
CROWD: Accepts user input and inserts it into the song
RETURN N: Jumps to line number N
END: Ends the program

### The vulnerability

```python
elif re.match(r"CROWD.*", line):
    crowd = input('Crowd: ')
    song_lines[lip] = 'Crowd: ' + crowd
```

The user input replaces the current line in the song structure, and the modified line is then processed in the next iteration.

### Exploitation
Injecting RETURN  command at the CROWD prompt:

 RETURN 0 jumps to  line 0 contains the flag in the secret_intro.

(Payload - ;RETURN 0)

 ie the semicolon allows multiple commands on one line.

### Solution
### 1. Connect to the server
```bash

nc verbal-sleep.picoctf.net 54708
```

### 2. Inject the Payload
Inject the payload on the CROWD prompt

```bash
;RETURN 0
```
```bash

#The flag picoCTF{70637h3r_f0r3v3r_c373964d}
```
