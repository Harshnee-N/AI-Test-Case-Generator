🧪 AI Test Case Generator

An AI-powered application that generates software test cases from feature requirements using Google's Gemini AI. Users can provide a feature description and select the application type and testing category to generate structured test cases.

🚀 Features

* Enter a feature name and description
* Select application type:

  * Web Application
  * Mobile Application
  * Desktop Application
  * REST API
* Select testing category:

  * Functional Testing
  * UI Testing
  * API Testing
  * Security Testing
* Generate AI-powered test cases using Gemini
* Generate:

  * Positive Test Cases
  * Negative Test Cases
  * Boundary Test Cases
  * Edge Test Cases
  * Assumptions

🛠️ Technologies Used

* Python
* Streamlit
* Google Gemini API
* python-dotenv

▶️ How to Run

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file and add your Gemini API key:

```text
GEMINI_API_KEY=your_api_key_here
```

Run the application:

```bash
streamlit run app.py
```
How It Works

1. Enter the feature name and description.
2. Select the application type.
3. Select the testing category.
4. Click **Generate Test Cases**.
5. Gemini analyzes the requirements and generates a structured test case report.




