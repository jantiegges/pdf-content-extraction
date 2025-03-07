import os
import pandas as pd

# Define the folder containing the .xlsx files
script_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.abspath(os.path.join(script_dir, ".."))
toplvl_folder_path = os.path.join(parent_dir, "input")

for folder_name in os.listdir(toplvl_folder_path):

    folder_path = os.path.join(toplvl_folder_path, folder_name)

    if os.path.isdir(folder_path):

        # Find all .xlsx files in the folder
        xlsx_files = [f for f in os.listdir(folder_path) if f.endswith(".xlsx")]

        if len(xlsx_files) < 1:
            print("No .xlsx files found in the specified folder.")
        else:
            # Load the first file as the base
            base_file = os.path.join(folder_path, xlsx_files[0])
            base_df = pd.read_excel(base_file)

            # Initialize final dataframe with the first column only
            final_df = pd.DataFrame()
            final_df[base_df.columns[0]] = base_df.iloc[:, 0]  # Keep only first column

            # Row for filenames
            header_row = [folder_name]  # First column header remains empty

            # Iterate over all files and collect the second column
            for file in xlsx_files:
                file_path = os.path.join(folder_path, file)
                df = pd.read_excel(file_path)

                if df.shape[1] < 2:  # Skip files with less than 2 columns
                    print(f"Skipping {file}: Less than 2 columns found.")
                    continue

                col_name = df.columns[1]  # Get original column name
                final_df[file] = df.iloc[:, 1]  # Add second column to final dataframe
                header_row.append(file.split("output_")[-1])  # Store filename as header

            # Convert header row to DataFrame
            header_df = pd.DataFrame([header_row], columns=final_df.columns)

            # Concatenate header row with data
            final_df = pd.concat([header_df, final_df], ignore_index=True)

            # Save the final merged DataFrame to a new .xlsx file
            output_path = os.path.join(folder_path, "outputs_merged.xlsx")
            final_df.to_excel(
                output_path, index=False, header=False
            )  # Disable default headers
