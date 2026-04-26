#!/usr/bin/env python3
"""
Script to remove lines containing iitm.ac.in domain from recipients.txt
"""

def clean_iitr_emails(input_file='recipients.txt', output_file='recipients.txt'):
    """
    Remove lines containing 'iitm.ac.in' from the input file
    
    Args:
        input_file: Path to the input file
        output_file: Path to the output file (defaults to same as input)
    """
    # Read all lines from the file
    with open(input_file, 'r') as f:
        lines = f.readlines()
    
    # Filter out lines containing 'iitm.ac.in'
    cleaned_lines = [line for line in lines if 'iitm.ac.in' not in line.lower()]
    
    # Count removed lines
    removed_count = len(lines) - len(cleaned_lines)
    
    # Write cleaned lines back to file
    with open(output_file, 'w') as f:
        f.writelines(cleaned_lines)
    
    print(f"Cleaned {input_file}")
    print(f"Total lines: {len(lines)}")
    print(f"Removed lines: {removed_count}")
    print(f"Remaining lines: {len(cleaned_lines)}")

if __name__ == "__main__":
    clean_iitr_emails()
