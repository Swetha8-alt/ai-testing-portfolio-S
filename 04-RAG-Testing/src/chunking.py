def create_chunks(
    pages,
    chunk_size=500,
    overlap=100
):

    chunks = []

    for page in pages:

        text = page["text"]

        start = 0
        chunk_number = 1

        while start < len(text):

            end = start + chunk_size

            chunk_text = text[start:end].strip()

            if chunk_text:

                chunks.append({
                    "id": (
                        f"page_{page['page']}_"
                        f"chunk_{chunk_number}"
                    ),
                    "page": page["page"],
                    "text": chunk_text
                })

            if end >= len(text):
                break

            start = end - overlap
            chunk_number += 1

    return chunks