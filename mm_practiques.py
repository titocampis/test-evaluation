import pandas as pd
import matplotlib.pyplot as plt

#########################################################################################
#
# Methods
#
#########################################################################################

#########################################################################################
#
# / Methods
#
#########################################################################################

#########################################################################################
#
# Variables
#
#########################################################################################
# Warning! Remember to clone the csv
# ------------------------------------------
csv_name = "alumnes_mim.csv"

groups_filter = None
# groups_filter = ["A"] # ["A", "B", "C", "D", "E", "F", "G", "H"]
round_dec = 1
export_csv = True

# practica_filter = None
practica_filter = ["Nom", "Cognoms", "Practica_final_mark", "Exam"]
# practica_filter = ["Nom", "Cognoms", "Grup_mim","P1", "P2", "P3", "TW1", "TW2", "TW3", "Practica_final_mark", "Exam"]

# Weigths
# ------------------------------------------
# Final weights
final_weight_practica = 0.5
final_exam_weight = 0.5

# Practica weights
practica_weight = 0.2833333333333333333333333333333
weights_practica = {
    "P1": practica_weight,
    "TW1": 0.333333333333333333333333333333333333 - practica_weight,
    "P2": practica_weight,
    "TW2": 0.333333333333333333333333333333333333 - practica_weight,
    "P3": practica_weight,
    "TW3": 0.333333333333333333333333333333333333 - practica_weight,
}

# Marks by group
groups_marks = {
    "A": {
        "P1": 7,
        "P2": 8,
        "P3": 6,
    },
    "B": {
        "P1": 10,
        "P2": 8,
        "P3": 9,        
    },
    "C": {
        "P1": 9,
        "P2": 9,
        "P3": 10,        
    },
    "D": {
        "P1": 10,
        "P2": 9.5,
        "P3": 8.5,        
    },
    "E": {
        "P1": 10,
        "P2": 7,
        "P3": 7,        
    },
    "F": {
        "P1": 10,
        "P2": 9.85,
        "P3": 10,        
    },
    "G": {
        "P1": 10,
        "P2": 10,
        "P3": 10,        
    },
    "H":{
        "P1": 10,
        "P2": 9.5,
        "P3": 9,
    },
    "Z": {
        "P1": 10,
        "P2": 10,
        "P3": 10,        
    }
}
#########################################################################################
#
# / Variables
#
#########################################################################################

#########################################################################################
#
# Main
#
#########################################################################################
df = pd.read_csv(csv_name)

print(f"Mitjana: {df['Exam'].describe()}")
# print(df["Exam"].round(1).mode())
print(f"Taxa de Suspensos {len(df[df['Exam'] < 5])/len(df):.3}")
print(df[df["Exam"] < 5][["Nom", "Cognoms", "Exam"]])
print("------------------")
df["Exam"].hist(bins=10)
plt.show()
# Calculate Practica Marks
# ------------------------------------------
# Test weights
sum_weights_practica = sum(weights_practica.values())
if round(sum_weights_practica, round_dec) != 1:
    print(f"Error: The total weight is {sum_weights_practica}, but it should be 1.")
    exit(1)

# Assign marks to groups
for group, marks in groups_marks.items():
    for practice, mark in marks.items():
        df.loc[df["Grup_mim"] == group, practice] = mark

# Calculate final mark
df["Practica_final_mark"] = 0
for practice, weight in weights_practica.items():
    df["Practica_final_mark"] += df[practice] * weight
df["Practica_final_mark"] = df["Practica_final_mark"].round(round_dec) # Needs to be done this way to avoid floating point errors

# Calculate Full Marks
# ------------------------------------------
# df["Nota_final"] = df["Practica_final_mark"] * final_weight_practica + df["Exam"] * final_exam_weight

if groups_filter:
    if practica_filter:
        print(df[practica_filter][df["Grup_mim"].isin(groups_filter)])
    else:
        print(df[df["Grup_mim"].isin(groups_filter)])
else:
    if practica_filter:
        print(df[practica_filter])
    else:
        print(df)

if export_csv:
    if practica_filter:
        df[practica_filter].to_csv("notes_" + csv_name, index=False)
    else:
        df.to_csv("notes_" + csv_name, index=False)

#########################################################################################
#
# / Main
#
#########################################################################################
