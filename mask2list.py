#!/usr/bin/env python3

import argparse

def find_set_bits(hex_value):
    """
    Converts a hexadecimal value to a 512-bit representation and prints the
    comma-separated bit numbers of each bit that is set to '1'.
    """
    # Convert hex to integer
    try:
        # The int() function in Python can handle arbitrarily large integers
        int_value = int(hex_value, 16)
    except ValueError:
        print("Error: Invalid hexadecimal input.")
        return

    # Convert integer to binary and remove the '0b' prefix
    binary_value = bin(int_value)[2:]

    # Ensure the input hex value isn't too large for 512 bits
    if len(binary_value) > 512:
        print(f"Error: Hex value {hex_value} is larger than 512 bits.")
        return

    # Pad the binary value to always be 512 bits
    padded_binary = binary_value.zfill(512)

    # A list to store the bit numbers of set bits ('1's)
    set_bits = []

    # Iterate through the padded binary string.
    # Index 0 corresponds to bit 511, and index 511 corresponds to bit 0.
    for index, bit_char in enumerate(padded_binary):
        if bit_char == '1':
            bit_number = 511 - index
            set_bits.append(bit_number)
            
    # The list is generated in descending order, so we reverse it for an ascending output.
    set_bits.reverse()

    # Print the final list of bit numbers, separated by a comma.
    print(",".join(map(str, set_bits)))


if __name__ == "__main__":
    # Set up argument parsing
    parser = argparse.ArgumentParser(
        description="Find and print the comma-separated bit numbers of set bits for a 512-bit hexadecimal value."
    )
    # 512 bits is 128 hexadecimal characters (512 / 4 = 128)
    parser.add_argument("hex_input", help="Hexadecimal input value (up to 128 characters)")

    # Parse command-line arguments
    args = parser.parse_args()

    # Call the function with the provided hex input
    find_set_bits(args.hex_input)
