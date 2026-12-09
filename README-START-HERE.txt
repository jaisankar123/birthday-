\
KAVYA BIRTHDAY SURPRISE — STREAMLIT EDITION
===========================================

This is a Python + Streamlit project (not a plain HTML website).

CONTENTS
--------
app.py                  Streamlit application
requirements.txt        Python dependency
assets/                 The two original photos you supplied
audio/                  Add your two MP3 files here
README-START-HERE.txt   This guide

STEP 1 — EXTRACT
----------------
1. Download the ZIP.
2. Right-click it in Windows File Explorer.
3. Choose Extract All.
4. Extract to a folder such as Desktop\Kavya_Birthday_Streamlit.

STEP 2 — ADD MUSIC
------------------
Open the audio folder and add:
- birthday-song.mp3  (traditional Happy Birthday track)
- soft-piano.mp3     (soft piano instrumental)

Keep the exact filenames. Music is not bundled in this ZIP.

STEP 3 — INSTALL PYTHON
----------------------
If Python is not installed, download it from:
https://www.python.org/downloads/

During installation, tick "Add Python to PATH", then complete installation.

STEP 4 — OPEN COMMAND PROMPT IN THE PROJECT FOLDER
--------------------------------------------------
1. Open the extracted Kavya_Birthday_Streamlit folder.
2. Click the File Explorer address bar.
3. Type cmd and press Enter.

A Command Prompt should open in this project folder.

STEP 5 — CREATE A VIRTUAL ENVIRONMENT (RECOMMENDED)
---------------------------------------------------
Run these commands one at a time:

    py -m venv .venv
    .venv\Scripts\activate

If the py command is not recognized, try:

    python -m venv .venv
    .venv\Scripts\activate

STEP 6 — INSTALL STREAMLIT
--------------------------
Run:

    python -m pip install --upgrade pip
    pip install -r requirements.txt

Wait for the installation to finish.

STEP 7 — RUN THE WEBSITE
------------------------
Run:

    streamlit run app.py

Streamlit should open the birthday website in your browser.
If it does not open automatically, copy the Local URL shown in Command Prompt
(usually http://localhost:8501) and paste it into Chrome.

STEP 8 — TEST THE EXPERIENCE
----------------------------
- Click the cake button and check the cake celebration.
- Confirm the birthday track is available.
- Open both letters and verify each photo and message.
- Confirm the piano track is available.
- Check the final message and EX signature.
- Test the app in a narrow/mobile browser window.

BROWSER AUDIO NOTE
------------------
Browsers may block autoplay. The app requests autoplay when a track is shown,
but if it does not start automatically, press Play in the Streamlit audio player.

STEP 9 — SHARE IT ONLINE (OPTIONAL)
-----------------------------------
For a public link, deploy the Streamlit app using Streamlit Community Cloud:
https://share.streamlit.io/

Typical deployment flow:
1. Create/sign in to a GitHub account.
2. Create a new repository.
3. Upload app.py, requirements.txt, assets/ and audio/ (including your MP3s).
4. Open Streamlit Community Cloud and connect your GitHub account.
5. Choose the repository, branch, and app.py as the main file.
6. Deploy and wait for the public app URL.
7. Test the public URL on your phone before sharing.

Important:
- Do not upload private or sensitive photos unless you have permission to share them.
- A public app link may be accessible to anyone who has it.
- Do not publish MP3 files unless you have permission to use and distribute them.
- If you update files in GitHub, Streamlit Cloud normally redeploys the app.

TROUBLESHOOTING
---------------
'streamlit' is not recognized:
    python -m pip install -r requirements.txt
    python -m streamlit run app.py

Missing photo:
    Ensure both .webp files remain inside assets/.

Music missing:
    Ensure the exact MP3 names are in audio/.

Port already in use:
    Run:
    streamlit run app.py --server.port 8502

The first Streamlit launch may take a little time while it starts.
