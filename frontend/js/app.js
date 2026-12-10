
const API_BASE_URL = "http://127.0.0.1:8000";

let resumeData = null;

const fileInput = document.getElementById("resume-file");
const uploadButton = document.getElementById("upload-button");
const jobButton = document.getElementById("analyse-job-button");
const uploadArea = document.getElementById("upload-area");

function showMessage(elementId, message, type = "") {
    const element = document.getElementById(elementId);
    element.textContent = message;
    element.className = `message ${type}`;
}

function createSkillTags(containerId, skills, type = "") {
    const container = document.getElementById(containerId);
    container.replaceChildren();

    if (!skills || skills.length === 0) {
        const empty = document.createElement("span");
        empty.className = "muted";
        empty.textContent = "None identified.";
        container.appendChild(empty);
        return;
    }

    skills.forEach(skill => {
        const tag = document.createElement("span");
        tag.className = `skill-tag ${type}`;
        tag.textContent = skill;
        container.appendChild(tag);
    });
}

async function getErrorMessage(response) {
    try {
        const data = await response.json();
        return data.detail || "Something went wrong.";
    } catch {
        return "Could not communicate with the server.";
    }
}


// File selection
fileInput.addEventListener("change", () => {
    const file = fileInput.files[0];

    if (!file) return;

    document.getElementById("file-name").textContent = file.name;
    showMessage("upload-message", "");
});


// Drag and drop
uploadArea.addEventListener("dragover", event => {
    event.preventDefault();
    uploadArea.classList.add("dragging");
});

uploadArea.addEventListener("dragleave", () => {
    uploadArea.classList.remove("dragging");
});

uploadArea.addEventListener("drop", event => {
    event.preventDefault();
    uploadArea.classList.remove("dragging");

    const file = event.dataTransfer.files[0];

    if (!file) return;

    const transfer = new DataTransfer();
    transfer.items.add(file);
    fileInput.files = transfer.files;

    fileInput.dispatchEvent(new Event("change"));
});


// Resume upload
uploadButton.addEventListener("click", async () => {
    const file = fileInput.files[0];

    if (!file) {
        showMessage("upload-message", "Please select a PDF resume.", "error");
        return;
    }

    if (!file.name.toLowerCase().endsWith(".pdf")) {
        showMessage("upload-message", "Only PDF files are supported.", "error");
        return;
    }

    if (file.size > 5 * 1024 * 1024) {
        showMessage("upload-message", "Maximum file size is 5 MB.", "error");
        return;
    }

    const formData = new FormData();
    formData.append("file", file);

    uploadButton.disabled = true;
    uploadButton.textContent = "Analysing resume...";

    try {
        const response = await fetch(`${API_BASE_URL}/resume/upload`, {
            method: "POST",
            body: formData
        });

        if (!response.ok) {
            throw new Error(await getErrorMessage(response));
        }

        const result = await response.json();
        resumeData = result;

        const analysis = result.analysis;

        document.getElementById("resume-status").textContent = "Analysed";
        document.getElementById("skills-count").textContent =
            analysis.technical_skills.length;

        createSkillTags("resume-skills", analysis.technical_skills);

        const sections = analysis.resume_sections;

        document.getElementById("education-content").textContent =
            sections.education || "No education section detected.";

        document.getElementById("experience-content").textContent =
            sections.experience || "No experience section detected.";

        document.getElementById("projects-content").textContent =
            sections.projects || "No projects section detected.";

        document.getElementById("certifications-content").textContent =
            sections.certifications || "No certifications section detected.";

        document.getElementById("resume-results").hidden = false;

        showMessage(
            "upload-message",
            "Resume analysed successfully!",
            "success"
        );

    } catch (error) {
        showMessage("upload-message", error.message, "error");
    } finally {
        uploadButton.disabled = false;
        uploadButton.textContent = "Analyse Resume";
    }
});


// Job analysis
jobButton.addEventListener("click", async () => {
    if (!resumeData) {
        showMessage("job-message", "Upload your resume first.", "error");
        return;
    }

    const jobDescription = document
        .getElementById("job-description")
        .value.trim();

    if (!jobDescription) {
        showMessage("job-message", "Paste a job description first.", "error");
        return;
    }

    const resumeSkills = resumeData.analysis.technical_skills;

    if (!resumeSkills.length) {
        showMessage(
            "job-message",
            "No recognised skills were detected in your resume.",
            "error"
        );
        return;
    }

    jobButton.disabled = true;
    jobButton.textContent = "Analysing...";

    try {
        const response = await fetch(`${API_BASE_URL}/jobs/analyze`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                resume_skills: resumeSkills,
                job_description: jobDescription
            })
        });

        if (!response.ok) {
            throw new Error(await getErrorMessage(response));
        }

        const result = await response.json();
        const percentage = result.match_percentage;

        document.getElementById("match-percentage").textContent =
            `${percentage}%`;

        document.getElementById("match-stat").textContent =
            `${percentage}%`;

        document.getElementById("match-circle").style.background =
            `conic-gradient(var(--green) ${percentage * 3.6}deg, #293650 0deg)`;

        document.getElementById("match-summary").textContent =
            `${result.matching_skills.length} of ${result.required_skills.length + result.preferred_skills.length} recognised skills match your resume.`;

        createSkillTags(
            "matching-skills",
            result.matching_skills,
            "match"
        );

        createSkillTags(
            "missing-skills",
            result.missing_skills,
            "missing"
        );

        createSkillTags(
            "required-missing-skills",
            result.required_missing_skills,
            "missing"
        );

        createSkillTags(
            "preferred-missing-skills",
            result.preferred_missing_skills,
            "missing"
        );

        const recommendationList =
            document.getElementById("recommendations-list");

        recommendationList.replaceChildren();

        result.recommendations.forEach(recommendation => {
            const item = document.createElement("li");
            item.textContent = recommendation;
            recommendationList.appendChild(item);
        });

        document.getElementById("empty-results").hidden = true;
        document.getElementById("analysis-results").hidden = false;

        document.getElementById("results-section").scrollIntoView({
            behavior: "smooth",
            block: "start"
        });

        showMessage("job-message", "Job analysis completed!", "success");

    } catch (error) {
        showMessage("job-message", error.message, "error");
    } finally {
        jobButton.disabled = false;
        jobButton.textContent = "Find My Skill Gaps";
    }
});


// Backend health check
async function checkBackend() {
    const status = document.querySelector(".status-pill");

    try {
        const response = await fetch(`${API_BASE_URL}/health`);

        if (!response.ok) throw new Error();

        status.innerHTML =
            '<span class="status-dot"></span> System online';

    } catch {
        status.textContent = "Backend offline";
        status.style.color = "var(--red)";
    }
}

checkBackend();


const interviewButton = document.getElementById(
    "generate-interview-button"
);

interviewButton.addEventListener("click", async () => {

    if (!resumeData) {
        showMessage(
            "interview-message",
            "Upload your resume first.",
            "error"
        );
        return;
    }

    const jobDescription = document
        .getElementById("job-description")
        .value.trim();

    if (!jobDescription) {
        showMessage(
            "interview-message",
            "Enter a job description first.",
            "error"
        );
        return;
    }

    interviewButton.disabled = true;
    interviewButton.textContent = "Generating questions...";

    try {
        const response = await fetch(
            `${API_BASE_URL}/interview/generate`,
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    resume_skills: resumeData.analysis.technical_skills,
                    job_description: jobDescription,
                    resume_text: resumeData.extracted_text
                })
            }
        );

        if (!response.ok) {
            throw new Error(await getErrorMessage(response));
        }

        const result = await response.json();

        const container = document.getElementById(
            "interview-questions"
        );

        container.replaceChildren();

        result.questions.forEach((item, index) => {

            const card = document.createElement("article");
            card.className = "question-card";

            const category = document.createElement("span");
            category.className = "question-category";
            category.textContent = item.category;

            const heading = document.createElement("h4");
            heading.textContent = `Question ${index + 1}`;

            const question = document.createElement("p");
            question.className = "question-text";
            question.textContent = item.question;

            const focus = document.createElement("p");
            focus.className = "question-focus";
            focus.textContent = `Focus: ${item.focus}`;

            const tip = document.createElement("p");
            tip.className = "question-tip";
            tip.textContent = `Preparation tip: ${item.answer_tip}`;

            card.append(category, heading, question, focus, tip);
            container.appendChild(card);
        });

        document.getElementById("interview-count").textContent =
            `${result.total_questions} questions generated`;

        document.getElementById("preparation-advice").textContent =
            result.preparation_advice;

        document.getElementById("interview-results").hidden = false;

        showMessage(
            "interview-message",
            "Interview questions generated successfully!",
            "success"
        );

        document.getElementById("interview-section").scrollIntoView({
            behavior: "smooth"
        });

    } catch (error) {
        showMessage(
            "interview-message",
            error.message,
            "error"
        );
    } finally {
        interviewButton.disabled = false;
        interviewButton.textContent = "Generate Interview Questions";
    }
});


const linkedinButton = document.getElementById("optimise-linkedin-button");

linkedinButton.addEventListener("click", async () => {
    const profileText = document.getElementById("linkedin-profile").value.trim();

    if (!profileText) {
        showMessage("linkedin-message", "Paste your LinkedIn profile first.", "error");
        return;
    }

    linkedinButton.disabled = true;
    linkedinButton.textContent = "Analysing profile...";

    try {
        const response = await fetch(`${API_BASE_URL}/linkedin/optimise`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                profile_text: profileText
            })
        });

        if (!response.ok) {
            throw new Error(await getErrorMessage(response));
        }

        const result = await response.json();

        document.getElementById("linkedin-headline").textContent = result.headline;
        document.getElementById("linkedin-about").textContent = result.about;

        const skillsContainer = document.getElementById("linkedin-skills");

if (!skillsContainer) {
    throw new Error("LinkedIn skills container is missing from index.html.");
}

skillsContainer.replaceChildren();

result.detected_skills.forEach(skill => {
    const span = document.createElement("span");
    span.className = "skill-tag";
    span.textContent = skill;
    skillsContainer.appendChild(span);
});

        const recommendations = document.getElementById("linkedin-recommendations");
        recommendations.replaceChildren();

        result.recommendations.forEach(item => {
            const li = document.createElement("li");
            li.textContent = item;
            recommendations.appendChild(li);
        });

        document.getElementById("linkedin-results").hidden = false;

        showMessage(
            "linkedin-message",
            "LinkedIn profile analysed successfully!",
            "success"
        );

        document.getElementById("linkedin-section").scrollIntoView({
            behavior: "smooth"
        });

    } catch (error) {
        showMessage("linkedin-message", error.message, "error");
    } finally {
        linkedinButton.disabled = false;
        linkedinButton.textContent = "Optimise LinkedIn Profile";
    }
});
