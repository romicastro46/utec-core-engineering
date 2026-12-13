#!/usr/bin/env python3


def print_matrix_integer(matrix=[[]]):
    for row in matrix:
        for idx, number in enumerate(row):
            if idx == len(row) - 1:
                print("{:d}".format(number), end="")
            else:
                print("{:d}".format(number), end=" ")
        print()
