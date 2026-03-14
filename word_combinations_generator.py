def generate_all_letter_pivot_combinations(first_name, last_name, filename="all_letter_brand_combos.txt"):
    # clean the name: remove spaces and keep casing consistnet for brandin
    raw_name = (first_name + last_name).replace(" ", "")
    n = len(raw_name)

    all_sequences = []

    # iterate through every letter in the name as a starting "pivot"
    for i in range(n):
        char_at_pivot = raw_name[i]

        # 1. Forward combinations from this letter e.g., if we are at 'M' in Mivule, it makes
        forward_from_here = []
        for j in range(i + 1, n + 1):
            forward_from_here.append(raw_name[i:j])

        # 2. Backward combinations from this letter
        backward_from_here = []
        for j in range(i, -1, -1):
            backward_from_here.append(raw_name[j:i+1])

        all_sequences.append({
            "letter": char_at_pivot,
            "position": i + 1,
            "forward": forward_from_here,
            "backward": backward_from_here
        })

    # save the expanded results to a file
    try:
        with open(filename, "w") as f:
            f.write(f"--- GLOBAL BRAND COMBINATIONS PER LETTER ---\n")
            f.write(f"Source Name: {first_name} {last_name}\n\n")

            for entry in all_sequences:
                f.write(f"POSITION {entry['position']}: {entry['letter']}")
                f.write("-" * 30 + "\n")

                f.write(f" Forward: {', '.join(entry['forward'])}\n")
                f.write(f" Backward: {', '.join(entry['backward'])}\n")
                f.write("\n")
            
        print(f"Complete! Exhautive list saved to {filename}")
        print(f"Generated combinations for {n} distinct letter positions.")

        
    except Exception as e:
        print(f"Error saving file: {e}")

if __name__ == "__main__":
    name1 = input("Enter First Name: ")
    name2 = input("Enter Last Name: ")
    generate_all_letter_pivot_combinations(name1, name2)
    
