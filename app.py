from flask import Flask, render_template, request

app = Flask(__name__)

SUBJECTS = [
    {"name": "English", "internal_max": 20, "terminal_max": 80},
    {"name": "Hindi", "internal_max": 20, "terminal_max": 80},
    {"name": "Maths", "internal_max": 20, "terminal_max": 80},
    {"name": "Science", "internal_max": 20, "terminal_max": 80},
    {"name": "SST", "internal_max": 20, "terminal_max": 80},
    {"name": "Computer", "internal_max": 50, "terminal_max": 50},
    {"name": "GK", "internal_max": 0, "terminal_max": 50},
    {"name": "Moral", "internal_max": 0, "terminal_max": 50},
    {"name": "English Writing", "internal_max": 0, "terminal_max": 25},
    {"name": "Hindi Writing", "internal_max": 0, "terminal_max": 25},
    {"name": "English Dictation", "internal_max": 0, "terminal_max": 25},
    {"name": "Hindi Dictation", "internal_max": 0, "terminal_max": 25},
]

INTERNAL_MAX_TOTAL = sum(s["internal_max"] for s in SUBJECTS)  # 150
TERMINAL_MAX_TOTAL = sum(s["terminal_max"] for s in SUBJECTS)  # 650
OVERALL_MAX = INTERNAL_MAX_TOTAL + TERMINAL_MAX_TOTAL  # 800


@app.route("/", methods=["GET", "POST"])
def index():
    report = None
    error = None

    if request.method == "POST":
        roll_no = request.form.get("roll_no", "").strip()
        if not roll_no:
            error = "Please enter the roll number."
        else:
            rows = []
            internal_total = 0
            terminal_total = 0
            try:
                for i, subject in enumerate(SUBJECTS):
                    imax = subject["internal_max"]
                    tmax = subject["terminal_max"]
                    internal = int(request.form.get(f"internal_{i}", "0")) if imax else 0
                    terminal = int(request.form.get(f"terminal_{i}", ""))

                    if not 0 <= internal <= imax:
                        raise ValueError(f'{subject["name"]}: Internal marks must be between 0 and {imax}.')
                    if not 0 <= terminal <= tmax:
                        raise ValueError(f'{subject["name"]}: Terminal marks must be between 0 and {tmax}.')

                    total = internal + terminal
                    internal_total += internal
                    terminal_total += terminal
                    rows.append({
                        "name": subject["name"], "internal": internal, "internal_max": imax,
                        "terminal": terminal, "terminal_max": tmax, "total": total,
                        "subject_max": imax + tmax
                    })

                overall_total = internal_total + terminal_total
                report = {
                    "roll_no": roll_no, "rows": rows,
                    "internal_total": internal_total, "internal_max_total": INTERNAL_MAX_TOTAL,
                    "terminal_total": terminal_total, "terminal_max_total": TERMINAL_MAX_TOTAL,
                    "overall_total": overall_total, "overall_max": OVERALL_MAX,
                    "percentage": round(overall_total / OVERALL_MAX * 100, 2)
                }
            except ValueError as exc:
                error = str(exc) or "Please enter valid whole-number marks."

    return render_template("index.html", subjects=SUBJECTS, report=report, error=error)


if __name__ == "__main__":
    app.run(debug=True)
