import os


def load_documents(data_folder="data"):
    """
    Load all .txt files from the data folder.

    Returns:
        documents (list): List of document texts
        filenames (list): Corresponding filenames
    """

    documents = []
    filenames = []

    for file in os.listdir(data_folder):

        if file.endswith(".txt"):

            path = os.path.join(data_folder, file)

            with open(path, "r", encoding="utf-8") as f:
                text = f.read()

            documents.append(text)
            filenames.append(file)

    return documents, filenames


if __name__ == "__main__":

    docs, names = load_documents()

    print(f"Loaded {len(docs)} documents\n")

    for name in names:
        print(name)