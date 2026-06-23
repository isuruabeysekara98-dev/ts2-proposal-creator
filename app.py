from flask import Flask, render_template
from utils import enumerate_pages, get_title
from constants import PAGE_FILENAMES

app = Flask(__name__)


@app.route("/<proposal_name>")
def render_proposal(proposal_name: str):
    if proposal_name not in PAGE_FILENAMES:
        return render_template("not-found.html"), 404

    page_filenames = PAGE_FILENAMES[proposal_name]
    pages = enumerate_pages(page_filenames, f"{proposal_name}/partials/")
    page_title = get_title(proposal_name)

    return render_template(
        "layout.html",
        pages=pages,
        page_title=page_title,
    )


if __name__ == "__main__":
    app.run(debug=True)
