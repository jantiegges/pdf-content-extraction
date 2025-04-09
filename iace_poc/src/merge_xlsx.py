import os
import pandas as pd


def loop_through_folders(folderpath: str) -> None:
    """
    Loops through each folder (directory) within a given folderpath.

    Args:
        folderpath (str): The path to the parent folder.
    """

    try:
        # Check if the folderpath exists and is a directory
        if not os.path.exists(folderpath):
            print(f"Error: Folderpath '{folderpath}' does not exist.")
            return
        if not os.path.isdir(folderpath):
            print(f"Error: '{folderpath}' is not a directory.")
            return

        # List all items in the folderpath
        items = os.listdir(folderpath)

        for item in items:
            item_path = os.path.join(folderpath, item)
            item_path = os.path.join(item_path, "vl-ocr")

            # Find all .xlsx files in the folder
            xlsx_files = [f for f in os.listdir(item_path) if f.endswith(".xlsx")]

            if len(xlsx_files) < 1:
                print("No .xlsx files found in " + item_path + ".")
            else:
                # Load the first file as the base
                base_file = os.path.join(item_path, xlsx_files[0])
                base_df = pd.read_excel(base_file)

                # Initialize final dataframe with the first column only
                final_df = pd.DataFrame()
                final_df[base_df.columns[0]] = base_df.iloc[
                    :, 0
                ]  # Keep only first column

                # Row for filenames
                header_row = [str(xlsx_files)]  # First column header remains empty

                # Iterate over all files and collect the second column
                for file in xlsx_files:
                    file_path = os.path.join(item_path, file)
                    df = pd.read_excel(file_path)

                    if df.shape[1] < 2:  # Skip files with less than 2 columns
                        print(f"Skipping {file}: Less than 2 columns found.")
                        continue

                    col_name = df.columns[1]  # Get original column name
                    final_df[file] = df.iloc[
                        :, 1
                    ]  # Add second column to final dataframe
                    header_row.append(
                        file.split("output_")[-1]
                    )  # Store filename as header

                # Convert header row to DataFrame
                header_df = pd.DataFrame([header_row], columns=final_df.columns)

                # Concatenate header row with data
                final_df = pd.concat([header_df, final_df], ignore_index=True)

                # Save the final merged DataFrame to a new .xlsx file
                output_path = os.path.join(item_path, "outputs_merged.xlsx")
                final_df.to_excel(
                    output_path, index=False, header=False
                )  # Disable default headers

    except Exception as e:
        print(f"An error occurred: {e}")


loop_through_folders("/home/dnygrt/ws/pdf-content-extraction/iace_poc/output")
