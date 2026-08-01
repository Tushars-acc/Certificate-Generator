

````markdown
# Certificate Generator Automation

A Python automation tool that generates personalized certificates in bulk from participant data stored in an Excel spreadsheet.

The system reads participant information from an Excel file, places the participant's name, certificate type, and college name onto a certificate template, and automatically generates an individual certificate for each participant.

## Features

- Generate certificates automatically from Excel data
- Process multiple participants in a single run
- Add participant names dynamically
- Add certificate or abstract titles dynamically
- Add college names dynamically
- Use a customizable certificate template
- Use custom fonts and font sizes
- Automatically create the output directory
- Generate unique certificate files for each participant
- Eliminate repetitive manual certificate editing

## How It Works

```text
Excel Spreadsheet
       ↓
Read Participant Data
       ↓
Extract Name, Certificate Type & College
       ↓
Load Certificate Template
       ↓
Add Personalized Information
       ↓
Generate Certificate
       ↓
Save Certificate
````

## Tech Stack

* Python
* Pandas
* Pillow (PIL)
* OpenPyXL
* OS / File System Automation

## Project Structure

```text
certificate-generator/
│
├── certificate_generator.py
├── template/
│   └── certificate.jpeg
│
├── data/
│   └── participants.xlsx
│
├── fonts/
│   └── times.ttf
│
├── certificates/
│
├── .gitignore
└── README.md
```

## Requirements

Python 3.9+ is recommended.

Install the required dependencies:

```bash
pip install pandas pillow openpyxl
```

## Input Excel Format

The program expects an Excel spreadsheet containing the following columns:

```text
Name of the Participant
Title of the Abstract
Name of the College
```

Example:

| Name of the Participant | Title of the Abstract   | Name of the College         |
| ----------------------- | ----------------------- | --------------------------- |
| Tushar                  | Artificial Intelligence | St. Peter's College         |
| Rahul                   | Machine Learning        | ABC Engineering College     |
| Priya                   | Computer Vision         | XYZ Institute of Technology |

Make sure the column names in the spreadsheet match the names expected by the Python script.

## Certificate Template

The application uses a certificate image as the base template.

Participant information is placed onto the template using predefined coordinates.

Example:

```python
NAME_POSITION = (542, 355)
CERT_TYPE = (144, 423)
CLG = (153, 388)
```

These coordinates determine where each piece of information appears on the certificate.

You can adjust them according to your certificate template.

## Font Configuration

The certificate uses a custom font:

```python
FONT_PATH = "times.ttf"
FONT_SIZE = 23
```

You can replace the font file and adjust the font size according to your requirements.

Make sure the font file is available at the configured path.

## Usage

### 1. Prepare the Excel Spreadsheet

Create an Excel file containing participant information.

Example:

```text
Name of the Participant | Title of the Abstract | Name of the College
Tushar                   | Artificial Intelligence | St. Peter's College
Rahul                    | Machine Learning        | ABC Engineering College
```

### 2. Add the Certificate Template

Place your certificate template inside the project directory.

For example:

```text
template/certificate.jpeg
```

### 3. Add the Font

Place your `.ttf` font file inside the project.

For example:

```text
fonts/times.ttf
```

### 4. Run the Program

Run:

```bash
python certificate_generator.py
```

The program will:

1. Read the Excel spreadsheet
2. Process each participant
3. Load the certificate template
4. Insert the participant's information
5. Generate an individual certificate
6. Save the generated certificates

Example output:

```text
certificates/Tushar_St.Peter'sCollege.pdf
certificates/Rahul_ABCEngineeringCollege.pdf
certificates/Priya_XYZInstitute.pdf

Done
```

## Customization

The certificate layout can be customized by changing the configuration values:

```python
NAME_POSITION = (542, 355)
CERT_TYPE = (144, 423)
CLG = (153, 388)

FONT_PATH = "times.ttf"
FONT_SIZE = 23
```

### Position

The coordinates follow the format:

```text
(x, y)
```

Increasing `x` moves the text to the right.

Increasing `y` moves the text downward.

### Font Size

Change:

```python
FONT_SIZE = 23
```

to increase or decrease the text size.

## Example Workflow

For a spreadsheet containing 100 participants, instead of manually creating 100 certificates:

```text
100 Participants
       ↓
One Excel Spreadsheet
       ↓
Run Python Script
       ↓
100 Personalized Certificates
```

This makes the process significantly faster and reduces repetitive manual work.

## Security & Privacy

Participant information may contain personal data.

Before publishing the project:

* Do not commit private participant information
* Do not commit real certificates containing personal information
* Do not commit personal Windows file paths
* Use sample data for demonstration
* Keep private datasets outside the repository

Example `.gitignore`:

```gitignore
__pycache__/
*.pyc
.env
*.xlsx
*.xls
certificates/
.vscode/
.idea/
```

## Current Limitations

* Certificate layout currently relies on fixed coordinates
* Requires a predefined certificate template
* Requires a compatible font file
* Input Excel columns must match the expected names
* Currently designed for a fixed certificate layout
* Output format depends on the image/template configuration

## Future Improvements

Potential improvements include:

* Support for multiple certificate templates
* Automatic text centering
* Automatic text resizing for long names
* GUI for selecting templates and Excel files
* Drag-and-drop text positioning
* PDF output optimization
* Unique certificate ID generation
* QR codes for certificate verification
* Digital certificate verification system
* Web-based certificate generation
* Email certificates automatically to participants
* Cloud storage integration
* Batch processing dashboard

## Learning Outcomes

This project provided practical experience with:

* Python automation
* Excel data processing
* Pandas
* Image manipulation with Pillow
* Dynamic text rendering
* File and directory automation
* Batch processing
* Template-based document generation

## Author

**Tushar S**

Computer Science Engineering Student

GitHub: @Tushars-acc

FONT_PATH = "fonts/times.ttf"
```


