from pathlib import Path

 

RESOURCES = Path(__file__).parent / 'resources'

WAYPOINTS = ["r", "o", "y", "g", "b", "v"]

 

def step_count(start: int, end: int) -> int:

     if WAYPOINTS.index(start) == WAYPOINTS.index(end):

        return 6

     if WAYPOINTS.index(start) < WAYPOINTS.index(end):

        return WAYPOINTS.index(end) - WAYPOINTS.index(start)

     return 6 - (WAYPOINTS.index(start) - WAYPOINTS.index(end))

 

def first_assignment() -> int:

    last_position = "r"

    total_steps = 0

    with open(RESOURCES / 'day2_input.txt') as file:

            instructions = file.readlines()[0]

            # for i in range(0, 10):

            #     print(WAYPOINTS[i % len(WAYPOINTS)])

            for i in instructions:

                total_steps += step_count(last_position, i)

                last_position = i

    return total_steps

   

 

def second_assignment() -> int:

    last_position = "r"

    total_steps = 0

    with open(RESOURCES / 'day2_input.txt') as file:

                instructions = file.readlines()[0]

                # instructions = "roygbvroygbvroygbv"

                counts = {"r": instructions.count("r"),

                          "o": instructions.count("o"),

                          "y": instructions.count("y"),

                          "g": instructions.count("g"),

                          "b": instructions.count("b"),

                          "v": instructions.count("v")

                        }

                """

                we start on r

                ideally we go to another r

                if no r is left, new ideal is v

                from v, ideal is v

                if no v is left, new ideal is b

                from b, ideal is b

                if no b is left, new ideal is g

                from g, ideal is g

                if no g is left, new ideal is y

                from y, ideal is y

                if no y is left, new ideal is o

                from o, ideal is o

                if no o is left, we should be done

                """

                new_instructions = f"{counts['r']*'r'}{counts['v']*'v'}{counts['b']*'b'}{counts['g']*'g'}{counts['y']*'y'}{counts['o']*'o'}"

                for i in new_instructions:

                                total_steps += step_count(last_position, i)

                                last_position = i

    return total_steps

 

print(f'answer to assignment 1 is: {first_assignment()}')  

print(f'answer to assignment 2 is: {second_assignment()}') #  6013