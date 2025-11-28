# # contributers: Reem Fatima, Sreeja Narahari
# transitions - statrt state, read, pop = new state, push
#({s[0]}, {t[0]}, {t[0]}) = ({s[1]}, {v[0]})
#         f"({s[1]}, {t[0]}, {v[0]}) = ({s[1]}, {v[1]})\n" 
#         f"({s[1]}, {t[0]}, {v[1]}) = ({s[1]}, mYZ)\n"
#         f"({s[1]}, {t[0]}, {v[0]}) = ({s[1]}, fYZ)\n" 
#         f"({s[1]}, {t[0]}, {v[0]}) = ({s[1]}, sYZ)\n" 
#         f"({s[1]}, {t[0]}, {v[0]}) = ({s[1]}, hYZ)\n" 
#         f"({s[1]}, {t[0]}, {v[2]}) = ({s[1]}, t)\n" 
#         f"({s[1]}, {t[0]}, {v[2]}) = ({s[1]}, w)\n" 
#         f"({s[1]}, {t[0]}, {v[2]}) = ({s[1]}, o)\n" 
#         f"({s[1]}, {t[0]}, {v[3]}) = ({s[1]}, bZ)\n" 
#         f"({s[1]}, {t[0]}, {v[3]}) = ({s[1]}, pZ)\n" 
#         f"({s[1]}, {t[0]}, {v[3]}) = ({s[1]}, jZ)\n" 
#         f"({s[1]}, {t[0]}, {v[3]}) = ({s[1]}, lambda)\n" 
#         f"({s[1]}, {t[1]}, {t[1]}) = ({s[1]}, lambda)\n" 
#         f"({s[1]}, {t[2]}, {t[2]}) = ({s[1]}, lambda)\n"
#         f"({s[1]}, {t[3]}, {t[3]}) = ({s[1]}, lambda)\n"
#         f"({s[1]}, {t[4]}, {t[4]}) = ({s[1]}, lambda)\n"
#         f"({s[1]}, {t[5]}, {t[5]}) = ({s[1]}, lambda)\n"
#         f"({s[1]}, {t[6]}, {t[6]}) = ({s[1]}, lambda)\n"
#         f"({s[1]}, {t[7]}, {t[7]}) = ({s[1]}, lambda)\n"
#         f"({s[1]}, {t[8]}, {t[8]}) = ({s[1]}, lambda)\n"
#         f"({s[1]}, {t[9]}, {t[9]}) = ({s[1]}, lambda)\n"
#         f"({s[1]}, {t[10]}, {t[10]}) = ({s[1]}, lambda)\n"
#     )
    

def simulate_pda(input_string):
    stack = ["S"]   # start with Start variable on stack
    i = 0           # pointer in input

    while stack:
        top = stack.pop()

        # Case 1 — top is a variable (non-terminal)
        if top == "S":
            # S → X
            stack.append("X")

        elif top == "X":
            # X → mYZ | fYZ | sYZ | hYZ
            if i < len(input_string) and input_string[i] in ["m","f","s","h"]:
                x = input_string[i]
                i += 1
                # push RHS in reverse order (stack behavior)
                stack.append("Z")
                stack.append("Y")
            else:
                return "reject"

        elif top == "Y":
            # Y → t | w | o
            if i < len(input_string) and input_string[i] in ["t","w","o"]:
                i += 1
            else:
                return "reject"

        elif top == "Z":
            # Z → bZ | pZ | jZ | λ
            if i < len(input_string) and input_string[i] in ["b","p","j"]:
                c = input_string[i]
                i += 1
                # Z -> cZ
                stack.append("Z")
            else:
                # Z → λ
                pass

        # Case 2 — top is a terminal (not used here since grammar expands only)
        else:
            return "reject"

    # Successfully accept if fully consumed input
    if i == len(input_string):
        return "accept"


def main():
    states = ["q0", "q1"]
    variables = ["S", "X", "Y", "Z"]
    terminals = ["lambda", "m", "f", "s", "h", "t", "w", "o", "b", "p", "j"]
    # print(transitions(terminals, states, variables))
    
    while True:
        user_input = input("Enter a string: ")
        print(simulate_pda(user_input))
    
    
main()
