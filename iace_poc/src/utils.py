import os
import pandas as pd
from typing import List
from tqdm import tqdm


def flatten_recursive(lst: List):
    """Flatten a list

    Args:
        lst: input list to flatten

    Returns:
        flattened list
    """

    flattened = []
    for item in lst:

        if isinstance(item, list):
            flattened.extend(flatten_recursive(item))
        else:
            flattened.append(item)

    return flattened


def merge_xlsx_outputs(folderpath: str) -> None:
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

        for item in tqdm(items, total=len(items), descr="🛠️  Merging .xlsx outputs"):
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


def get_xlsx_files(folder_path: str) -> List:
    """
    Returns a list of all .xlsx files in the given folder, excluding "outputs_merged.xlsx".

    Args:
        folder_path (str): The path to the folder to search.

    Returns:
        list: A list of .xlsx file paths.
    """
    xlsx_files = []
    try:
        for filename in os.listdir(folder_path):
            if filename.endswith(".xlsx") and filename != "outputs_merged.xlsx":
                file_path = os.path.join(folder_path, filename)
                if os.path.isfile(file_path):
                    xlsx_files.append(file_path)
        return xlsx_files
    except FileNotFoundError:
        print(f"Error: Folder not found at {folder_path}")
        return []


def xlsx_to_markdown_files(xlsx_path: str) -> None:
    """
    Loads an XLSX file, creates a folder, and saves the content of the second column
    of each row (starting from the second row) into separate markdown files.

    Args:
        xlsx_path: The path to the XLSX file.
    """
    try:
        df = pd.read_excel(xlsx_path)
    except FileNotFoundError:
        print(f"Error: File not found at {xlsx_path}")
        return
    except Exception as e:
        print(f"Error reading XLSX file: {e}")
        return

    # Extract the filename without the extension
    filename_without_extension = os.path.splitext(os.path.basename(xlsx_path))[0]
    abs_folder_path = os.path.split(os.path.splitext(xlsx_path)[0])[0]
    folder_name = f"markdowns_{filename_without_extension}"

    # Create the folder if it doesn't exist
    os.makedirs(os.path.join(abs_folder_path, folder_name), exist_ok=True)

    # Iterate through rows starting from the second row (index 1)
    for index, row in df.iloc[0:].iterrows():
        try:
            file_name = str(row.iloc[0])  # first column
            file_content = str(row.iloc[1])  # second column

            file_path = os.path.join(
                abs_folder_path, os.path.join(folder_name, f"{file_name}.md")
            )

            with open(file_path, "w", encoding="utf-8") as f:
                f.write(file_content)

        except (IndexError, ValueError) as e:
            print(
                f"Warning: Issue processing row {index+2} : {e}"
            )  # index +2 to show the correct excel row number.
        except Exception as e:
            print(f"Warning: Issue processing row {index+2} : {e}")


def create_markdowns_from_xlsx(folderpath: str) -> None:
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

        for item in tqdm(items, total=len(items), desc="🛠️  Saving .md from .xlsx"):
            item_path = os.path.join(folderpath, item)
            item_path = os.path.join(item_path, "vl-ocr")

            # Check if the item is a directory
            if os.path.isdir(item_path):
                xlsx_files = get_xlsx_files(item_path)

                for xfile in xlsx_files:
                    xlsx_to_markdown_files(xfile)

    except Exception as e:
        print(f"An error occurred: {e}")


def postprocess_markdowns(folderpath):
    raise NotImplementedError
