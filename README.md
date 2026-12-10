# Student Marks Management System

## Marks structure
- English, Hindi, Maths, Science, SST: Internal 20 + Terminal 80 each.
- Computer: Internal 50 + Terminal 50.
- GK and Moral: Terminal 50 each; no Internal marks.
- English Writing, Hindi Writing, English Dictation, Hindi Dictation: Terminal 25 each; no Internal marks.

Maximum totals: Internal 150 + Terminal 650 = 800.

## Run in VS Code
1. Extract this ZIP.
2. Open the extracted `student_marks_management_v2` folder in VS Code.
3. In the VS Code terminal run: `python -m pip install flask`
4. Run: `python app.py`
5. Open `http://127.0.0.1:5000` in your browser.

The page asks only for Roll Number. Subject totals update while typing. The report shows Internal, Terminal, Total and percentage out of 800.
