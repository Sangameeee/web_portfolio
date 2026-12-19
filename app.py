from flask import Flask, render_template
import os
from datetime import date
import content


app = Flask(__name__)


@app.context_processor
def inject_profile():
    # Used by the base template: name, email, links and footer year.
    # asset_version changes with the CSS and JS, so browsers don't reuse stale cached copies.
    asset_version = int(max(os.path.getmtime(os.path.join(app.static_folder, f)) for f in ("css/site.css", "js/site.js")))
    return {"profile": content.PROFILE, "current_year": date.today().year, "asset_version": asset_version}


@app.route('/')
def home():
    return render_template(
        'index.html',
        publications=content.PUBLICATIONS,
        submissions=content.SUBMISSIONS,
        experience=content.EXPERIENCE,
        featured_projects=content.FEATURED_PROJECTS,
        other_projects=content.OTHER_PROJECTS,
        education=content.EDUCATION,
        certifications=content.CERTIFICATIONS,
        skills=content.SKILLS,
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5001))
    app.run(debug=True, port=port)
