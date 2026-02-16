#include <cs50.h>
#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

string rotate(string text, int f);

int main(int argc, string argv[])
{
    // Make sure program was run with just one command-line argument
    if (argc != 2)
    {
        printf("Usage: ./caesar key\n");
        return 1;
    }
    // Make sure every character in argv[1] is a digit
    string x = argv[1];
    for (int i = 0; x[i] != '\0'; i++)
    {
        if (isdigit(x[i]) == 0)
        {
            printf("Usage: ./caesar key\n");
            return 1;
        }
    }
    // Convert argv[1] from a `string` to an `int`
    int f = atoi(x);
    // Prompt user for plaintext
    string text = get_string("plaintext:  ");
    // For each character in the plaintext:
    string t = rotate(text, f);

    printf("ciphertext: %s\n", t);
}

string rotate(string text, int f)
{
    // 𝑐𝑖=(𝑝𝑖+𝑘) % 26
    for (int i = 0; text[i] != '\0'; i++)
    {
        if (isalpha(text[i]) == 0)
        {
            if (isupper(text[i]) == 0)
            {
                int l = text[i] - 'A';
                int d = (l + f) % 26;
                text[i] = 'A' + d;
            }
            else
            {
                int l = text[i] - 'a';
                int d = (l + f) % 26;
                text[i] = 'a' + d;
            }
        }
    }
    return text;
}


