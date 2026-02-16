#include <ctype.h>
#include <cs50.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
string rotate(string text, int f);
int main(int argc, string argv[])
{
    // Make sure program was run with just one command-line argument
    if(argc != 2)
    {
        printf("Usage: ./caesar key\n");
        return 0;
    }
    // Make sure every character in argv[1] is a digit
    string x = argv[1];
    for(int i = 0; x[i] != '\0'; i++)
    {
        if (isdigit(x[i]) == 0)
        {
            printf("Usage: ./caesar key\n");
            return 0;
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
    int sum;
    for(int i = 0; text[i] != '\0'; i++)
    if(isalpha(text[i]) == 1)
    {
        if(isupper(text[i]) == 1)
        {
            int l = text[i] - 'A';
            int d = (l + f) % 26;
            char c = text[i] - d
        }
        else
        {
            int l = text[i] - 'a';
            int d = (l + f) % 26;
            char c = text[i] - d
        }
    }
    else
    {
        
    }
    return sum;
}
