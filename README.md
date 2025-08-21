# What's the issue?

In a society like ours, where our personal info are all over the internet, having some privacy is difficult.

One of the best things you can do is having a strong password that bad guys find hard to get.

# How did I solve the issue?

1. First of all we have to declare: _"when a password is secure?"_
   A password is secure when it meet those parameters:

   - **Lenght:** 12 characters or more.
     - To protect against brute force attacks.
   - **Complexity:** must have combinations of character types.
   - Does not include personal or easily guessable information.
   - Is unique (not reused across multiple sites or services).
     - Because if an hacker gets one password it will have access to more things of your own.

2. I used the _re_ module to search if the password met the character parameters.

3. I assigned a score (1 to 5) to the password.
   5 is the highest, 1 is the lowest.
