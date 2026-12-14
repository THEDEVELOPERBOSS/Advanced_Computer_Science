import random

us_states_and_capitals = {
    "Alabama": "Montgomery",
    "Alaska": "Juneau",
    "Arizona": "Phoenix",
    "Arkansas": "Little Rock",
    "California": "Sacramento",
    "Colorado": "Denver",
    "Connecticut": "Hartford",
    "Delaware": "Dover",
    "Florida": "Tallahassee",
    "Georgia": "Atlanta",
    "Hawaii": "Honolulu",
    "Idaho": "Boise",
    "Illinois": "Springfield",
    "Indiana": "Indianapolis",
    "Iowa": "Des Moines",
    "Kansas": "Topeka",
    "Kentucky": "Frankfort",
    "Louisiana": "Baton Rouge",
    "Maine": "Augusta",
    "Maryland": "Annapolis",
    "Massachusetts": "Boston",
    "Michigan": "Lansing",
    "Minnesota": "Saint Paul",
    "Mississippi": "Jackson",
    "Missouri": "Jefferson City",
    "Montana": "Helena",
    "Nebraska": "Lincoln",
    "Nevada": "Carson City",
    "New Hampshire": "Concord",
    "New Jersey": "Trenton",
    "New Mexico": "Santa Fe",
    "New York": "Albany",
    "North Carolina": "Raleigh",
    "North Dakota": "Bismarck",
    "Ohio": "Columbus",
    "Oklahoma": "Oklahoma City",
    "Oregon": "Salem",
    "Pennsylvania": "Harrisburg",
    "Rhode Island": "Providence",
    "South Carolina": "Columbia",
    "South Dakota": "Pierre",
    "Tennessee": "Nashville",
    "Texas": "Austin",
    "Utah": "Salt Lake City",
    "Vermont": "Montpelier",
    "Virginia": "Richmond",
    "Washington": "Olympia",
    "West Virginia": "Charleston",
    "Wisconsin": "Madison",
    "Wyoming": "Cheyenne"
}

for quiz_num in range (1, 36):
    states = list(us_states_and_capitals.keys())
    random.shuffle(states)
    
    with open(f"quiz_{quiz_num}.txt", "w") as quiz_file:
        with open(f"answer_key_{quiz_num}.txt", "w") as answer_file:
    
            for state in states:
                correct_answer = us_states_and_capitals[state]
                while True:
                        wrong_answers = random.sample(list(us_states_and_capitals.values()), k=3)                    
                        if correct_answer not in wrong_answers:
                            break
                answer_sheet = wrong_answers
                answer_sheet.append(correct_answer)
                random.shuffle(answer_sheet)
                quiz_file.write(f"{state}\n")
                quiz_file.write(f"A. {answer_sheet[0]}\n")
                quiz_file.write(f"B. {answer_sheet[1]}\n")
                quiz_file.write(f"C. {answer_sheet[2]}\n")
                quiz_file.write(f"D. {answer_sheet[3]}\n")
                quiz_file.write("\n-------------------\n\n")

                cor_pos = answer_sheet.index(correct_answer)
                if cor_pos == 0:
                    answer_file.write(f"A. {state}: {correct_answer}\n")
                elif cor_pos == 1:
                    answer_file.write(f"B. {state}: {correct_answer}\n")
                elif cor_pos == 2:
                    answer_file.write(f"C. {state}: {correct_answer}\n")
                elif cor_pos == 3:
                    answer_file.write(f"D. {state}: {correct_answer}\n")