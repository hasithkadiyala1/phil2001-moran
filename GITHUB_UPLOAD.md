# Put phil2001-moran on GitHub

The project code is now published at https://github.com/hasithkadiyala1/phil2001-moran. The upload instructions below are retained for someone creating their own copy. The public interactive app requires separate hosting.

## Easiest option: GitHub Desktop

1. Unzip `phil2001-moran.zip` and keep the `phil2001-moran` folder.
2. Install GitHub Desktop from https://desktop.github.com/ and sign in to your GitHub account.
3. Choose **File → Add Local Repository**, select this folder, and if prompted that it is not a repository, choose **create a repository here**. Use `phil2001-moran` as its name; ensure the resulting repository contains `app.py` at the top level rather than an extra nested folder.
4. Review the files in Changes. Include the source, tests, README, requirements, disclosure, validation, and `.github/workflows/tests.yml`. Exclude `.venv`, caches, and any personal files.
5. Commit the files with summary `Build PHIL 2001 Moran simulator` if Desktop has not already made the initial commit.
6. Click **Publish repository**. Select your own account as owner. Uncheck **Keep this code private** if you want your professor to access it publicly, then publish.
7. Click **View on GitHub**. Verify that `app.py`, `moran.py`, `README.md`, and `tests/` appear at the repository root. Open Actions and wait for Tests to finish. The local validation report is not a claim that a future GitHub Actions run has passed.

## Browser upload alternative

1. Sign in at https://github.com/ and create a new repository named `phil2001-moran`.
2. Select the visibility you want. Leave the initial README, license, and gitignore options unchecked because the files are supplied here.
3. On the empty repository page, choose **uploading an existing file**.
4. Drag the **contents** of the unzipped project folder into the upload area, then commit. Do not upload just the ZIP: GitHub does not expand it into source files.
5. Hidden folders may be omitted by your file browser. On Mac press Command+Shift+. to show hidden files, and include `.github` and `.gitignore`. Verify all files after uploading. GitHub Desktop handles these more reliably.

## Optional: give your professor a live app link

1. Publish the code to GitHub first.
2. Visit https://share.streamlit.io/ and sign in.
3. Create an app from your repository, choose its default branch and `app.py` as the entrypoint. Use Python 3.11 in advanced settings when available.
4. Deploy. Wait for the app to open and run the Neutral experiment.
5. Share both the GitHub repository link and the live Streamlit link. Verify public access in a signed-out browser before submission.

The app requires no secrets, API keys, databases, or paid services. `requirements.txt` supplies the runtime packages. EGTtools is used only for optional testing, so it is not required on Streamlit hosting.
