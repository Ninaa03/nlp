from langchain_text_splitters import CharacterTextSplitter

def load_text(file_path):

    with open(file_path, "r", encoding="utf-8") as file:

        text = file.read()

    splitter = CharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = splitter.split_text(text)

    return chunks