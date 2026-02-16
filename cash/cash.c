#include <cs50.h>
#include <stdio.h>
int calculate_quarters(int cents);
int calculate_Tenc(int cents);
int calculate_fivec(int cents);
int calculate_onec(int cents);

int main(void)
{

    int cents;
    do
    {
        cents = get_int("Change owed: ");
    }
    while (cents < 0);

    int quarters = calculate_quarters(cents);

  // cents = cents - (quarters * 25) - (Tenc * 10) - (fivec * 5) - (onec * 1);

    cents = cents - (quarters * 25);
    int Tenc = calculate_Tenc(cents);
    cents = cents - (Tenc * 10);

    int fivec = calculate_fivec(cents);
    cents = cents - (fivec * 5);

    int onec = calculate_onec(cents);
    cents = cents - (onec * 1);

    if (cents == 0)
        printf("%i\n", quarters + Tenc + fivec + onec);
}

int calculate_quarters(int cents)
{
    int quarters = 0;
    while (cents >= 25)
    {
        quarters++;
        cents = cents - 25;
    }
    return quarters;
}

int calculate_Tenc(int cents)
{
    int Tenc = 0;
    while (cents >= 10 && cents < 25)

    {
        Tenc++;
        cents = cents - 10;
    }
    return Tenc;
}

int calculate_fivec(int cents)
{
    int fivec = 0;
    while (cents >= 5 && cents < 10)
    {
        fivec++;
        cents = cents - 5;
    }
    return fivec;
}

int calculate_onec(int cents)
{
    int onec = 0;
    while (cents >= 1 && cents < 5)
    {
        onec++;
        cents = cents - 1;
    }
    return onec;
}


