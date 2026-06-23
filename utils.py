import os


def enumerate_pages(page_filenames: list[str], base_path: str) -> list[dict]:
    pages = []
    total_pages = len(page_filenames)
    for idx, page_filename in enumerate(page_filenames, start=1):
        page_path = os.path.join(base_path, page_filename)
        pages.append(
            {
                "path": page_path,
                "number": idx,
                "total": total_pages,
            }
        )
    return pages


def get_title(proposal_name: str) -> str:
    return f"{proposal_name.replace('-', ' ').title()} Proposal"
