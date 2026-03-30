# Save this file as name_args.py
import sys

# Check if command line arguments are provided
if len(sys.argv) > 1:
    first_name = sys.argv[1]
    surname = sys.argv[2] if len(sys.argv) > 2 else "" # Handle optional surname
    print(f"Your name is {first_name} {surname}")
else:
    print("Please provide your first and last name as command line arguments.")
