from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from app.database import engine, get_db
from app.models.case_study import CaseStudy, Base
from app.schemas.case_study import CaseStudyCreate, CaseStudyResponse
from app.services.case_study_generator import analyze_github_repo, generate_case_study
import markdown

# YE LINE TABLE BANAYE GI
Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Case Study Generator Pro")

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <html>
    <head>
        <title>AI Case Study Generator Pro</title>
        <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
        <style>
            body {font-family: 'Inter', sans-serif; background: #F8FAFC; color: #1E293B; text-align: center; padding-top: 120px; margin: 0;}
            .box {max-width: 700px; margin: auto; padding: 40px;}
            h1 {font-size: 3rem; font-weight: 700; color: #0F172A; margin-bottom: 10px;}
            p {font-size: 1.2rem; color: #64748B; margin-bottom: 30px;}
            code {background: #E2E8F0; padding: 12px 16px; border-radius: 8px; color: #2563EB; font-size: 1rem; display: inline-block;}
        </style>
    </head>
    <body>
        <div class="box">
            <h1>AI Case Study Generator Pro</h1>
            <p>Generate premium, investor-grade case studies from any public GitHub repository</p>
            <p>Use: POST /generate-case-study with JSON</p>
            <code>http://127.0.0.1:8000/docs</code>
        </div>
    </body>
    </html>
    """

@app.post("/generate-case-study", response_model=CaseStudyResponse)
async def create_case_study(request: CaseStudyCreate, db: Session = Depends(get_db)):
    github_data = analyze_github_repo(str(request.github_url))
    if "error" in github_data:
        raise HTTPException(status_code=400, detail=github_data["error"])
    
    case_study_md = generate_case_study(github_data, request.project_description)
    
    db_case_study = CaseStudy(
        project_title=github_data.get("name", "Unknown Project"),
        github_url=str(request.github_url),
        project_description=request.project_description,
        generated_case_study=case_study_md,
        user_id=1  # 3. USER_ID INTEGER ME SAVE KIYA. 1 = Guest User
    )
    db.add(db_case_study)
    db.commit()
    db.refresh(db_case_study)
    
    return CaseStudyResponse(
        id=db_case_study.id,
        project_title=db_case_study.project_title,
        github_url=db_case_study.github_url,
        project_description=db_case_study.project_description,
        generated_case_study=db_case_study.generated_case_study,
        created_at=db_case_study.created_at.isoformat()
    )

@app.get("/generate-case-study", response_class=HTMLResponse)
async def get_case_study(url: str, db: Session = Depends(get_db)):
    github_data = analyze_github_repo(url)
    if "error" in github_data:
        return HTMLResponse(f"<h1>Error: {github_data['error']}</h1>")
        
    case_study_md = generate_case_study(github_data, "No description provided")
    case_study_html = markdown.markdown(case_study_md, extensions=['tables'])
    
    # DB me save bhi kar do
    db_case_study = CaseStudy(
        project_title=github_data.get("name", "Unknown Project"),
        github_url=url,
        project_description="No description provided",
        generated_case_study=case_study_md,
        user_id=1
    )
    db.add(db_case_study)
    db.commit()

    # 1. DOWNLOAD BUTTON ADD KIYA
    download_button = """
    <div style="position:fixed; top:20px; right:20px; z-index:999;">
    <button onclick="window.print()" style="padding:12px 24px; background:#38BDF8; color:white; border:none; border-radius:10px; cursor:pointer; font-size:16px; font-weight:600; box-shadow: 0 4px 15px rgba(56,189,248,0.4);">
    📥 Download PDF
    </button>
    </div>
    """
    
    css = """
        body {font-family: 'Inter', sans-serif; background: #0F172A; color: #CBD5E1; margin: 0; padding: 40px 20px;}
        .container {background: #1E293B; max-width: 900px; margin: auto; padding: 60px; border-radius: 20px; border: 1px solid #334155;}
        h1 {font-size: 2.8rem; font-weight: 700; color: #FFFFFF; border-bottom: 3px solid #38BDF8; padding-bottom: 20px;}
        h2 {font-size: 1.6rem; font-weight: 600; color: #38BDF8; margin-top: 50px;}
        @media print { .container {border: none; box-shadow: none;} button {display: none;} }
    """
    
    html_content = f"""
    <html>
        <head>
            <title>Case Study: {github_data.get('name', 'Project')}</title>
            <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
            <style>{css}</style>
        </head>
        <body>
            {download_button}
            <div class="container">{case_study_html}</div>
        </body>
    </html>
    """
    return html_content

# 2. EDIT CASE STUDY API ADD KI
@app.put("/edit-case-study/{case_study_id}")
async def edit_case_study(case_study_id: int, new_content: str, db: Session = Depends(get_db)):
    db_case_study = db.query(CaseStudy).filter(CaseStudy.id == case_study_id).first()
    if db_case_study is None: 
        raise HTTPException(status_code=404, detail="Case Study not found")
    
    db_case_study.generated_case_study = new_content
    db.commit()
    db.refresh(db_case_study)
    return {"message": "Case Study Updated Successfully", "id": case_study_id}

# BONUS: VIEW ALL
@app.get("/all-case-studies")
async def get_all_case_studies(db: Session = Depends(get_db)):
    case_studies = db.query(CaseStudy).all()
    return case_studies