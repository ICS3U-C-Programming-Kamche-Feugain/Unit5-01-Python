#!/usr/bin/env python3\
# Created By:Kamche
# Created on: December 1, 2026
# This program asks the user for celsuis degrees
# and covert it to fahrenheit using calculated formula to
# determine the F
def fahrenheit():
    # convert Celsius to Fahrenheit

    # Ask the user for a celsius degrees input
    Tc = float(input("Enter temperature in Celsius: "))

    # calculate the user input using this formula
    Tf = (9 / 5) * Tc + 32

    # display the total
    print("The temperature in Fahrenheit is {} F".format(Tf))


def main():
    # this function just calls other function

    # call function
    fahrenheit()


if __name__ == "__main__":
    main()
