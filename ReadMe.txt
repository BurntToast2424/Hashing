Hashing:
The code takes an input string, and hashes it. It does not include salt, so using it for password validation would be inadvised.

Cipher:
A variation of a Caesar Sipher, it also substitutes numbers, and seperately from letters. Potentially a bad idea from not seperating the two, but it leads to there being 260 distinct shifts instead of 36. After inputting a shift ammount, the code demonstraits what it does to a message, encrypting and then decrypting it.