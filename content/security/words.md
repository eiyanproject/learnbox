Words the security lessons use again and again. Every lesson shows these meanings on hover; a lesson's own Chapter 0 wins.

| Term | Meaning |
|---|---|
| **vulnerability** | a weakness that an attacker could use |
| **exploit** | a way of using a weakness, or the code that does it |
| **payload** | the part of a message or attack that does the work |
| **attack surface** | every place where an attacker could try to get in |
| **attacker** | someone trying to do what they are not allowed to do |
| **threat model** | a list of who might attack, what they want and how |
| **mitigation** | something that makes an attack harder or less harmful |
| **defence in depth** | several protections, so that one failing is not enough |
| **least privilege** | giving only the permissions that are needed |
| **authentication** | proving who someone is |
| **authorization** | deciding what they are allowed to do |
| **credentials** | what proves who you are, such as a name and password |
| **session** | the time one user is signed in |
| **cookie** | a small value the browser stores and sends back to the site with each request |
| **plaintext** | data anyone can read, not encrypted |
| **ciphertext** | data after encryption |
| **encryption** | making data unreadable without the key |
| **decryption** | making it readable again with the key |
| **symmetric encryption** | the same key locks and unlocks |
| **asymmetric encryption** | one key locks and a different key unlocks |
| **public key** | the key of a pair that anyone may have |
| **private key** | the key of a pair that only its owner may have |
| **digital signature** | proof, made with a private key, of who wrote something and that it has not changed |
| **certificate** | a signed statement that a public key belongs to a name |
| **hashing** | turning data into a short fixed-size value that cannot be turned back |
| **digest** | the value a hash produces |
| **SHA-256** | a widely used hash; its result is 32 bytes |
| **salt** | random bytes added to a password before hashing, so equal passwords look different |
| **brute force** | trying every possibility |
| **dictionary attack** | trying a list of likely passwords |
| **nonce** | a number used only once |
| **integrity** | knowing that data has not been changed |
| **confidentiality** | keeping data from people who should not see it |
| **HMAC** | a hash made with a secret key, which proves who sent a message |
| **SQL** | the language for asking a database questions |
| **SQL injection** | input that is run as part of a database question |
| **command injection** | input that is run as a shell command |
| **cross-site scripting**, **XSS** | input that runs as code in another user's browser |
| **CSRF** | cross-site request forgery: another site makes your browser send a request you did not mean |
| **path traversal** | using `../` to reach files outside the allowed folder |
| **sanitize** | remove or neutralise dangerous parts of an input |
| **escaping** | writing special characters so that they count as plain text |
| **input validation** | checking that input has the form you expect |
| **buffer overflow** | writing past the end of a piece of memory |
| **memory address** | the number of one place in memory |
| **shell** | the program that reads and runs typed commands |
| **HTTP** | the text rules that browsers and web servers use to talk |
| **HTTPS** | HTTP inside encryption |
| **TLS** | the encryption behind HTTPS |
| **SSH** | a way to log in to another machine over an encrypted connection |
| **TCP** | a connection that delivers every byte, in order |
| **UDP** | single messages sent with no check that they arrive |
| **DNS** | the system that turns names into IP addresses |
| **IP address** | a device's address on a network |
| **localhost** | this computer itself, as a network address |
| **firewall** | allows or blocks network traffic by rules |
| **packet** | one unit of data sent over a network |
| **port scan** | trying many ports to see which services answer |
| **intrusion detection** | watching for signs of an attack |
| **false positive** | an alarm about something harmless |
| **false negative** | an attack that raised no alarm |
| **timestamp** | the date and time of an event |
| **baseline** | a record of the normal state, to compare with later |
| **forensics** | working out afterwards what happened on a system |
| **incident** | a security event that needs a response |
| **malware** | software made to do harm |
| **metadata** | information about a file, such as its date and author |
| **magic bytes**, **magic number** | the first bytes of a file, which show its real type |
| **hexadecimal**, **hex** | base 16: the digits 0 to 9, then a to f; two of them make one byte |
| **byte** | a number from 0 to 255 |
| **little-endian** | stored with the smallest part of the number first |
| **big-endian** | stored with the largest part of the number first |
| **Base64** | a way to write bytes as plain letters; it hides nothing |
| **XOR** | compares bits: 1 where they differ, 0 where they are the same |
| **entropy** | how unpredictable data is; encrypted data looks fully random |
| **regular expression** | a small language for describing patterns in text |
| **setuid** | a mark on a program that makes it run with its owner's rights |
| **environment variable** | a named setting that the shell hands to the programs it starts |

| Name | What it means |
|---|---|
| `root` | the user who may do everything on Linux |
| `sudo` | runs one command as `root` |
| `chmod` | changes who may read, write or run a file |
| `GET` | the web request that reads something |
| `POST` | the web request that sends something in |
| `127.0.0.1` | this computer itself, as a network address |
| `secrets` | the Python module for random values that nobody can predict |
| `hashlib` | the Python module for hashes |
