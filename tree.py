import time
import os
import random

def clear_console():
    """clears the console screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_tree(lights):
    """display Christmas tree"""
    tree = [
        "           *           ",
        "          ***          ",
        "         *****         ",
        "        *******        ",
        "       *********       ",
        "      ***********      ",
        "     *************     ",
        "    ***************    ",
        "   *****************   ",
        "  *******************  ",
        " ********************* ",
        "          ***          ",
        "          ***          "
    ]

    # ANSI color codes
    colors = {
        'R': '\033[31m',  # Red
        'G': '\033[32m',  # Green
        'Y': '\033[33m',  # Yellow
        'B': '\033[34m',  # Blue
        'M': '\033[35m',  # Magenta
        'C': '\033[36m',  # Cyan
        'RESET': '\033[0m'
    }

    # print the tree row by row
    for y, row in enumerate(tree):
        line = ""
        for x, char in enumerate(row):
            if char == '*':
                # leave the top star yellow
                if y == 0 and x == 11:
                    color = colors['Y']
                else:
                    color = lights.get((x, y), colors['G'])
                line += color + '*' + colors['RESET']
            else:
                line += char
        print(line)

    message = "🎄🎅  FELIPE IS NOT YOUR DAD!  Or however you say it... 🎅🎄"
    final_message = '\033[32m' + message + colors['RESET']
    print("\n" + final_message)

def main():
    width = 23
    height = 13

    while True:
        # randomly assign colors to tree lights
        lights = {}
        for y in range(height):
            for x in range(width):
                if random.random() < 0.25:
                    lights[(x, y)] = '\033[' + random.choice(['31m', '32m', '33m', '34m', '35m', '36m'])
        
        clear_console()
        print_tree(lights)
        time.sleep(0.4)

if __name__ == "__main__":
    main()
