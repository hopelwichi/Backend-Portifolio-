from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()


@app.get("/", response_class=HTMLResponse)
async def portfolio():
    html_content = """
<!DOCTYPE html>
<html>
<head>
    <title>Hope Lwichi - Backend Portfolio</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 0;
            padding: 40px;
            background-color: #f5f5f5;
        }
        .container {
            max-width: 900px;
            margin: auto;
            background: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        h1 {
            color: #2c3e50;
            border-bottom: 3px solid #3498db;
            padding-bottom: 10px;
        }
        h2 {
            color: #2c3e50;
        }
        .student-info {
            background-color: #e8f4fd;
            padding: 20px;
            border-radius: 8px;
            margin: 20px 0;
        }
        .admission {
            color: #2980b9;
            font-weight: bold;
        }
        .assignment {
            margin: 15px 0;
            padding: 18px;
            background-color: #f8f9fa;
            border-left: 4px solid #3498db;
            border-radius: 8px;
        }
        .assignment:hover {
            background-color: #e8f4fd;
        }
        .assignment a {
            color: #0366d6;
            text-decoration: none;
            font-weight: bold;
        }
        .assignment a:hover {
            text-decoration: underline;
        }
        .badge {
            display: inline-block;
            background-color: #3498db;
            color: white;
            padding: 4px 10px;
            border-radius: 12px;
            margin-right: 10px;
            font-size: 13px;
        }
        .topic {
            display: block;
            color: #7f8c8d;
            margin-top: 8px;
            font-size: 14px;
        }
        .not-submitted {
            color: #e67e22;
            font-weight: bold;
        }
        .footer {
            margin-top: 30px;
            padding-top: 20px;
            border-top: 1px solid #ddd;
            text-align: center;
            color: #95a5a6;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Backend Development Portfolio</h1>
        <div class="student-info">
            <p>
                <strong>Student Name:</strong>
                Hope Lwichi
            </p>
            <p>
                <strong>Admission Number:</strong>
                <span class="admission">
                    C027-01-0847/2024
                </span>
            </p>
            <p>
                <strong>Email:</strong>
                hope.lwichi24@students.dkut.ac.ke
            </p>
        </div>
        <h2>Backend Assignments</h2>
        <p>
            Click on an assignment to view the complete code on GitHub.
        </p>
        <div class="assignment">
            <a href="https://github.com/hopelwichi/GigHub-API---C027-01-0847-2024.git" target="_blank">
                <span class="badge">Lesson 1</span>
                HTTP & Your First API
            </a>
            <span class="topic">
                FastAPI + Uvicorn, HTTP Methods, Status Codes
            </span>
        </div>
        <div class="assignment">
            <a href="https://github.com/hopelwichi/GigHub-API---C027-01-0847-2024.git" target="_blank">
                <span class="badge">Lesson 2</span>
                Docker - Packaging Your API
            </a>
            <span class="topic">
                Containers, Dockerfiles, Docker Compose
            </span>
        </div>
        <div class="assignment">
            <a href="https://github.com/hopelwichi/GigHub-API---C027-01-0847-2024.git" target="_blank">
                <span class="badge">Lesson 3</span>
                Routing, Parameters & Request Bodies
            </a>
            <span class="topic">
                Path Parameters, Query Parameters, Pydantic Validation
            </span>
        </div>
        <div class="assignment">
            <a href="https://github.com/hopelwichi/hopebookstore-api.git" target="_blank">
                <span class="badge">Lesson 4</span>
                PostgreSQL & SQLModel - Your First Database
            </a>
            <span class="topic">
                ORM, Database Migrations, SQLModel
            </span>
        </div>
        <div class="assignment">
            <a href="https://github.com/hopelwichi/LAB-5-Back-end-.git" target="_blank">
                <span class="badge">Lesson 5</span>
                CRUD Operations
            </a>
            <span class="topic">
                Create, Read, Update, Delete with Error Handling
            </span>
        </div>
        <div class="assignment">
            <a href="https://github.com/hopelwichi/LAB-5-with-LAB-6-version-C027-01-0847-2024.git" target="_blank">
                <span class="badge">Lesson 6</span>
                Error Handling & Validation
            </a>
            <span class="topic">
                HTTPException, Custom Validators, Global Handlers
            </span>
        </div>
        <div class="assignment">
            <a href="https://github.com/hopelwichi/LAB8-C027-01-0847-204-Healthtracker.git" target="_blank">
                <span class="badge">Lesson 7</span>
                User Authentication - JWT & Password Hashing
            </a>
            <span class="topic">
                JWT Tokens, bcrypt, Login/Register Endpoints
            </span>
        </div>
        <div class="assignment">
            <a href="https://github.com/hopelwichi/LAB-8---C027-01-0847-2024.git" target="_blank">
                <span class="badge">Lesson 8</span>
                Authorization & Rate Limiting
            </a>
            <span class="topic">
                RBAC, Dependency Injection, Rate Limiting
            </span>
        </div>
        <div class="assignment">
            <a href="https://github.com/hopelwichi/LAB-8---C027-01-0847-2024.git" target="_blank">
                <span class="badge">Lesson 9</span>
                File Uploads & External APIs
            </a>
            <span class="topic">
                File Validation, httpx, Environment Variables
            </span>
        </div>
        <div class="assignment">
            <span class="badge">Lesson 10</span>
            <span class="not-submitted">
                Testing & Deployment (Cloud) - Not Submitted Yet
            </span>
            <span class="topic">
                Pytest, CI/CD, Render Deployment
            </span>
        </div>
        <div class="footer">
            <p>Deployed on Render | Last Updated: August 2026</p>
            <p>Backend Development Portfolio</p>
        </div>
    </div>
</body>
</html>
"""

    return HTMLResponse(content=html_content)