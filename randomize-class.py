import random as rd
import pandas as pd

#########################################################################################
#
# Variables
#
#########################################################################################
input_csv_name = "classe.csv"
student_column_name = "Nombre"
output_csv_name = "random-class.csv"
output_columns = ["Students", "2-Fails", "1-Fails", "Mark"]

#########################################################################################
#
# Main
#
#########################################################################################
# Import df from csv
df = pd.read_csv(input_csv_name)

# Extract students list
students_list = df["Nombre"].tolist()

# Randomize students list
rd.shuffle(students_list)

# Create custom dict full of empty strings ""
custom_students_dict = {col: [""] * len(students_list) for col in output_columns}

# Fill the first column with the student names
custom_students_dict[output_columns[0]] = students_list

# Create custom df from dict
custom_students_df = pd.DataFrame(custom_students_dict)

# Export to csv
custom_students_df.to_csv(output_csv_name, index=False)

