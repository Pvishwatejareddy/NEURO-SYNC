from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
import os
import pandas as pd

# PDF generation
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors

app = FastAPI()

# -----------------------------
# Enable CORS
# -----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_FOLDER = "uploaded_papers"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

stored_text = ""
employees_df = None


# -----------------------------
# Home
# -----------------------------
@app.get("/")
def home():
    return {"message": "NeuroSync Backend Running"}


# -----------------------------
# Upload Dataset
# -----------------------------
@app.post("/upload/")
async def upload_file(file: UploadFile = File(...)):

    global stored_text
    global employees_df

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())

    if file.filename.endswith(".csv"):
        employees_df = pd.read_csv(file_path)
        stored_text = employees_df.to_string()

    elif file.filename.endswith(".txt"):
        with open(file_path, "r", encoding="utf-8") as f:
            stored_text = f.read()

    else:
        stored_text = "File uploaded but format not supported."

    return {
        "filename": file.filename,
        "message": "File processed and stored successfully"
    }


# -----------------------------
# Research Gap Finder
# -----------------------------
@app.get("/query/")
def query(question: str):

    global stored_text

    if stored_text == "":
        return {"message": "No dataset uploaded yet"}

    question = question.lower()
    insights = []

    if "gap" in question:
        insights.append("Research Gap: Few systems automatically assign tasks using AI.")
        insights.append("Research Gap: Workload balancing using intelligent agents is underexplored.")
        insights.append("Research Gap: Real-time project coordination using AI agents is limited.")

    if "workflow" in question or "task" in question:
        insights.append("AI agents can break complex projects into smaller tasks.")
        insights.append("Tasks can be distributed automatically based on employee skills.")

    if "dataset" in question:
        insights.append("Dataset shows employees with multiple technical skills.")
        insights.append("Opportunity exists to automate project assignment using this dataset.")

    if len(insights) == 0:
        insights.append("Dataset analyzed successfully.")

    return {
        "question": question,
        "analysis": insights
    }


# -----------------------------
# Workflow Agent
# -----------------------------
@app.post("/assign-tasks/")
def assign_tasks(project: str):

    global employees_df

    if employees_df is None:
        return {"message": "Upload employee dataset first"}

    tasks = [
        {"task": "Data collection", "skill": "data", "hours": 6},
        {"task": "Model development", "skill": "machine", "hours": 12},
        {"task": "API development", "skill": "python", "hours": 8},
        {"task": "Testing", "skill": "test", "hours": 5},
        {"task": "Deployment", "skill": "devops", "hours": 4}
    ]

    workload = {}
    assignments = []

    for _, row in employees_df.iterrows():
        name = str(row.get("name", "Unknown"))
        workload[name] = 0

    for task in tasks:

        suitable = []

        for _, row in employees_df.iterrows():
            name = str(row.get("name", "Unknown"))
            skills = str(row.get("skills", "")).lower()

            if task["skill"] in skills:
                suitable.append(name)

        best_employee = None
        min_load = 999

        for emp in suitable:
            if workload[emp] < min_load:
                min_load = workload[emp]
                best_employee = emp

        if best_employee:
            workload[best_employee] += task["hours"]
        else:
            best_employee = "No suitable employee found"

        assignments.append({
            "task": task["task"],
            "assigned_to": best_employee,
            "estimated_hours": task["hours"]
        })

    return {
        "project": project,
        "assignments": assignments
    }


# -----------------------------
# Download Workflow as PDF
# -----------------------------
@app.get("/download-workflow/")
def download_workflow(project: str):

    global employees_df

    if employees_df is None:
        return {"message": "Upload employee dataset first"}

    tasks = [
        {"task": "Data collection", "skill": "data", "hours": 6},
        {"task": "Model development", "skill": "machine", "hours": 12},
        {"task": "API development", "skill": "python", "hours": 8},
        {"task": "Testing", "skill": "test", "hours": 5},
        {"task": "Deployment", "skill": "devops", "hours": 4}
    ]

    workload = {}
    assignments = []

    for _, row in employees_df.iterrows():
        name = str(row.get("name", "Unknown"))
        workload[name] = 0

    # assign tasks same way as workflow agent
    for task in tasks:

        suitable = []

        for _, row in employees_df.iterrows():
            name = str(row.get("name", "Unknown"))
            skills = str(row.get("skills", "")).lower()

            if task["skill"] in skills:
                suitable.append(name)

        best_employee = None
        min_load = 999

        for emp in suitable:
            if workload[emp] < min_load:
                min_load = workload[emp]
                best_employee = emp

        if best_employee:
            workload[best_employee] += task["hours"]
        else:
            best_employee = "No suitable employee"

        assignments.append([
            task["task"],
            best_employee,
            str(task["hours"]) + " hrs"
        ])

    pdf_path = "workflow_report.pdf"

    styles = getSampleStyleSheet()

    elements = []

    # Title
    elements.append(
        Paragraph(
            "<font size=24 color='#0077cc'><b>NeuroSync AI Workflow Report</b></font>",
            styles['Title']
        )
    )

    elements.append(Spacer(1,20))

    elements.append(
        Paragraph(
            f"<font size=14><b>Project:</b> {project}</font>",
            styles['Normal']
        )
    )

    elements.append(Spacer(1,30))

    table_data = [["Task", "Assigned To", "Estimated Time"]] + assignments

    table = Table(table_data, colWidths=[200,150,120])

    table.setStyle([
        ("BACKGROUND",(0,0),(-1,0),colors.darkblue),
        ("TEXTCOLOR",(0,0),(-1,0),colors.white),
        ("ALIGN",(0,0),(-1,-1),"CENTER"),
        ("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),
        ("BOTTOMPADDING",(0,0),(-1,0),12),
        ("BACKGROUND",(0,1),(-1,-1),colors.whitesmoke),
        ("GRID",(0,0),(-1,-1),1,colors.grey),
    ])

    elements.append(table)

    elements.append(Spacer(1,40))

    elements.append(
        Paragraph(
            "<font size=10 color='grey'>Generated by NeuroSync Autonomous Workflow AI Agent</font>",
            styles['Normal']
        )
    )

    pdf = SimpleDocTemplate(pdf_path, pagesize=letter)
    pdf.build(elements)

    return FileResponse(
        pdf_path,
        media_type="application/pdf",
        filename="NeuroSync_Workflow_Report.pdf"
    )