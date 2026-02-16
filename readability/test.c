#include <ctype.h>
#include <cs50.h>
#include <math.h>
#include <stdio.h>
#include <string.h>
int count_letters(string text);
int count_words(string text);
int count_sentences(string text);

int main(void)
{
    // Prompt the user for some text
    string text = get_string("Text: ");

    // Count the number of letters, words, and sentences in the text
    int letters = count_letters(text);
    int words = count_words(text);
    int sentences = count_sentences(text);

    float index = 0.0588 * (letters / words * 100) - 0.296 * (sentences / words * 100) - 15.8;


    if(index > 16)
    {
        printf("Grade 16+\n");
    }
    else if(index < (0.5))
    {
        printf("Before Grade 1\n");
    }
    else
    {
        printf("Grade %f\n", round(index));
    }
    // printf("%f\n", index);

}

int count_letters(string text)
{
    int sum = 0;
    for(int i = 0; text[i] != '\0'; i++)
    {
        if (isalpha(text[i]))
        {
            sum++;
        }
    }
    return sum;
}

int count_words(string text)
{
    int sum = 0;
    for(int i = 0; text[i] != '\0'; i++)
    {
        if(text[i] == ' ')
        {
            sum++;
        }
    }
    sum++;
    return sum;
}

int count_sentences(string text)
{
    int sum = 0;
    for(int i = 0; text[i] != '\0'; i++)
    {
        if(text[i] == '.' || text[i] == '?' ||text[i] == '!')
        {
            sum++;
        }
    }
    return sum;
}

    // printf("%i\n", letters);
    // printf("%i\n", words);
    // printf("%i\n", sentences);
    // printf("%i\n", index);
// One fish. Two fish. Red fish. Blue fish. 
