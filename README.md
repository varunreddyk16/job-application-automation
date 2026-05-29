# Job Application Automation

Automates job application workflows using Selenium by navigating job listings, detecting Easy Apply opportunities, filling forms, and conditionally skipping complex applications.

## Features

- Automated job workflow handling
- Easy Apply detection
- Form filling automation
- Conditional skipping for complex applications
- Environment variable configuration
- Exception handling for robust execution

## Tech Stack

- Python
- Selenium
- Chrome WebDriver
- python-dotenv

## Project Structure

```text
Job_Application_Automation/
│
├── main.py
├── requirements.txt
├── .env.example
├── screenshots/
│   ├── login_page.png
│   ├── jobs_page.png
│   └── applied_job.png
├── README.md
└── .gitignore
```


## Installation

Clone repository:

```bash
git clone https://github.com/varunreddyk16/job-application-automation.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file:

```env
LINKED_IN_EMAIL=your_email
LINKED_IN_PASSWORD=your_password
PHONE_NUMBER=your_phone
```

## Usage

Run:

```bash
python main.py
```

Workflow:

1. Script opens LinkedIn login page
2. User logs in manually
3. Script navigates to jobs page
4. Detects Easy Apply opportunities
5. Fills forms automatically
6. Skips complex applications


## Screenshots

### Login Page

![Login](screenshots/login_page.png)

### Job Search Page

![Jobs](screenshots/jobs_page.png)

### Jobs Applied

![Jobs Applied](screenshots/applied_job.png)

## Future Improvements

- Session persistence using cookies
- Dynamic job filters
- Multi-role searches
- Better handling for UI changes
- Support for additional job platforms