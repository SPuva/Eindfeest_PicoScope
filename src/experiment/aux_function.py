from pathlib import Path

def name_file(filename:str, wave: str) -> str:
    """This function creates distinct file names for both the graph and the csv files,
    taking into account the names that already have been used.

    Args:
        filename (str): Filename chosen: graph, csv treated or csv raw.
        type (str): to indicate the model used, turtle or rocket.
        suffix (str): the ending '.csv' or 'png'.

    Returns:
        str: suitable file name
    """
    path = Path(filename)
    counter = 1
    while True:
        new_path = path.with_name(f"{wave}_{counter:03d}.png")
        if not new_path.exists():
            break
        counter += 1
    return str(new_path)