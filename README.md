**Cloud-Powered Image Recognition App**

This project uses FastAPI and the Google Cloud Vision API to analyze an uploaded image and return descriptive labels.

**How to Run**

1.  **Clone this repository.**
2.  **Add Credentials:** Create a `credentials.json` file from your Google Cloud service account and place it in this folder.
3.  **Install libraries:** `pip install -r requirements.txt`
4.  **Run the server:** `uvicorn main:app --reload`