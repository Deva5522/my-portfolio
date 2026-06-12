from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    portfolio_data = {
        "name": "Devanandana Suresh",
        "title": "Computer Science & Engineering Student",
        "year_college": "4th Year | St. Thomas College of Engineering and Technology, Chengannur",
        "bio": "Innovative and driven Computer Science student with a strong foundation in Cybersecurity, Machine Learning, and Full-Stack Development. Demonstrated expertise in architecting scalable backend systems, implementing secure cloud infrastructure, and integrating advanced AI/ML architectures into production applications.",
        
        "skills": {
            "Languages": ["Python", "SQL", "Java", "C", "JavaScript", "HTML", "CSS"],
            "Web & Backend": ["React", "TypeScript", "FastAPI", "Flask", "Node.js", "Django", "RESTful APIs"],
            "Databases, Cloud & Tools": ["PostgreSQL", "MongoDB", "Firebase", "GCP", "AWS", "Docker", "Git", "Postman", "Linux"],
            "AI/ML & Cybersecurity": ["Machine Learning", "Gemini API", "RAG Frameworks", "Penetration Testing Tools"],
            "Productivity & Design": ["Microsoft Excel", "PowerPoint", "Word", "Canva Graphics"]
        },
        
        "projects": [
            {
                "title": "Canteen Connect",
                "subtitle": "Smart Canteen Management System",
                "tech": "React • FastAPI • Python • SQL",
                "description": "A comprehensive full-stack application designed to streamline college canteen operations, handle real-time automated data flows, and aggressively reduce structural catering food waste profiles.",
                "role": "Architected full-stack system integrations, constructed production data APIs, and designed comprehensive database schemas and ER diagrams.",
                "impact": "Successfully reduced campus canteen food waste metrics by 40% over the implementation cycle."
            },
            {
                "title": "DreamLens",
                "subtitle": "AI Vision Board Platform",
                "tech": "FastAPI • React • Gemini API • RAG",
                "description": "A cutting-edge full-stack web application leveraging artificial intelligence to help users generate personalized vision boards and track macro objectives via intelligent recommendation algorithms.",
                "role": "Engineered scalable backend APIs with robust state management and optimized generative context window parameters using Retrieval-Augmented Generation (RAG).",
                "impact": "Achieved a 45% increase in recommendation accuracy and boosted user goal-tracking consistency by 60% through runtime optimization."
            }
        ],
        
        "timeline": [
            {
                "period": "2023 - Present",
                "title": "B.Tech in Computer Science & Engineering",
                "institution": "St. Thomas College of Engineering and Technology, Chengannur",
                "details": "Building a core technical foundation in secure system architectures, relational database management systems, and machine learning deployment cycles."
            },
            {
                "period": "Aug 2025 - Apr 2026",
                "title": "Social Media Head",
                "institution": "IEDC (Innovation and Entrepreneurship Development Centre)",
                "details": "Spearheaded digital branding and multi-platform visual identities for IEDC Summit 2025 & Future 1.0. Cultivated a 50% growth in core social engagement metrics, driving a 35% increase in verified event registrations."
            },
            {
                "period": "2025 - 2026",
                "title": "Active Member",
                "institution": "Google Developer Groups (GDG) & Robotics Club",
                "details": "Collaborating on developer ecosystems, engaging in community technical workshops, and contributing to open-source software prototypes and hardware automation projects."
            },
            {
                "period": "Early 2026",
                "title": "Google Cloud Study Jam Participant",
                "institution": "Google Cloud Platform",
                "details": "Completed rigorous hands-on GCP training modules covering secure cloud infrastructure, identity access configuration management, and scalable cloud-based lab environments."
            }
        ]
    }
    return render_template('portfolio.html', data=portfolio_data)

if __name__ == '__main__':
    app.run(debug=True)